"""Release checks for the wheel-specific part identities, BOM and guide files."""
from collections import Counter
import csv
import json
from pathlib import Path
import os
import shutil
import subprocess
from tempfile import TemporaryDirectory

import numpy as np
from PIL import Image
import pymupdf
import trimesh
import yaml

from working_assembly import inventory
from working_fit import fitted
from working_pieces import ROOT, local_mesh, stations
from working_printed_pieces import describe, digest


def require(condition, path):
    if not condition:
        raise ValueError(f"Wheel release check failed for {path}")


def standalone(leaf, mesh):
    exe = os.environ.get("OPENSCAD_EXE") or shutil.which("openscad.com") or "openscad"
    with TemporaryDirectory() as td:
        source = Path(td) / "print.scad"
        target = source.with_suffix(".stl")
        shutil.copyfile(leaf / "3dpr.scad", source)
        subprocess.run([exe, "--hardwarnings", "--export-format", "binstl", "-o", target, source],
                       cwd=td, check=True, timeout=180)
        rebuilt = trimesh.load_mesh(target)
        require(rebuilt.is_volume and rebuilt.body_count == 1, leaf)
        require(np.allclose(rebuilt.bounds, mesh.bounds, atol=.001), leaf)
        require(np.isclose(rebuilt.volume, mesh.volume, rtol=1e-5), leaf)


def check_pieces(folder, part, scad):
    specs = part["oobb_details"]["printed_pieces"]
    rows = describe(folder, specs)
    require(rows == json.loads((folder / "pieces.json").read_bytes()), folder)
    for (spec, body), row in zip(stations(folder, part), rows, strict=True):
        leaf = folder / row["folder"]
        require(yaml.safe_load((leaf / "piece.yaml").read_bytes()) == row, leaf)
        stem = spec.get("source", "3dpr_" + row["role"])
        for ext in ("scad", "stl"):
            require(digest(folder / f"{stem}.{ext}") == digest(leaf / f"3dpr.{ext}"), leaf)
        mesh = local_mesh(spec, body)
        require(mesh.export(file_type="stl") == (leaf / "3dpr.stl").read_bytes(), leaf)
        require(abs(mesh.bounds[0, 2]) < .001, leaf)
        with Image.open(leaf / "3dpr.png") as png:
            require(png.getbbox() and min(png.size) >= 200, leaf)
        if scad:
            standalone(leaf, mesh)


def check_guide(folder, part, **kwargs):
    scad = kwargs.get("scad", False)
    browser = kwargs.get("browser", False)
    check_pieces(folder, part, scad)
    output = folder / "assembly"
    items, assets = inventory(folder, part["guide"])
    hardware = ROOT / "source_file/assembly"
    sources = json.loads((hardware / "provenance.json").read_bytes())
    for key in part["guide"]["hardware"]:
        asset, = [row for row in sources if row["id"] == items[key]["id"]]
        require(digest(assets[key][0]) == asset["sha256"] and asset["repo"] == items[key]["repo"], asset)
    fit = json.loads((folder / "fit_checks.json").read_bytes())
    require(fit["status"] == "PASS" and max(fit["overlap_mm3"].values()) <= .0001, folder)
    require(fit["source_sha256"] == {k: digest(v[0]) for k,v in assets.items()}, folder)
    report = json.loads((output / "validation.json").read_bytes())
    book = json.loads((output / "assembly_manifest.json").read_bytes())
    expected = sum(item["quantity"] for item in items.values())
    require(report["status"] == "passed" and report["physical_items"] == book["physical_item_count"] == expected, output)
    require(book["print_layout_sha256"] == digest(folder / "3dpr_solidcraft.stl"), output)
    require(book["parts"] == items and book["placements"] == json.loads(json.dumps(fitted(part))), output)
    require(book["book"]["details"][:-1] == [s["action"] for s in part["guide"]["steps"]] + part["guide"]["notes"],output)
    with (output / "parts.csv").open(encoding="utf8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    require(len(rows) == len(items) == len({row["key"] for row in rows}), output)
    for row in rows:
        item = items[row["key"]]
        for field in ("id", "name", "short_url", "identity_source", "quantity"):
            require(row[field] == str(item[field]), row)
    introduced = []
    for step, config in zip(book["steps"], part["guide"]["steps"], strict=True):
        require(all(step[k] == v for k, v in config.items()), config["title"])
        introduced.extend(step["add"])
        require(introduced == step["cumulative"], output)
        require(Counter(book["placements"][name][0] for name in step["add"]) == step["loose_parts"], output)
    require(Counter(introduced) == Counter(book["placements"].keys()), output)
    require(Counter(v[0] for v in book["placements"].values()) == {k:v["quantity"] for k,v in items.items()}, output)
    pdf = output / "assembly_instructions.pdf"
    html = pdf.with_suffix(".html")
    require(html.stat().st_size > pdf.stat().st_size, html)
    with pymupdf.open(pdf) as doc:
        require(len(doc) == 8, pdf)
        for page in doc:
            require(np.allclose([page.rect.width, page.rect.height], np.array([297,210])*72/25.4, atol=.05), pdf)
            for block in page.get_text("blocks"):
                require(page.rect.contains(pymupdf.Rect(block[:4])), (pdf, page.number, block[:4]))
        for page in (doc[2], doc[3]):
            links = {link.get("uri") for link in page.get_links()}
            for item in items.values():
                require({item["identity_source"], item["short_url"]} <= links, (pdf, item))
    if browser:
        from presentation.scripts.lib.verify_offline import verify
        verify(html, pdf)
