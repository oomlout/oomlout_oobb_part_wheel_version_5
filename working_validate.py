"""Check generated CAD, catalogue links and editable print projects offline."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from urllib.parse import unquote
from xml.etree import ElementTree
from zipfile import ZipFile

from PIL import Image
import numpy as np
import trimesh
import yaml

from working_navigation import leaf_path
from working_oomp import records
from working_oomp_populate import catalogue
from working_scad import centred_grid


def verify_hash(path, expected):
    if sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Hash mismatch for {path}")


def check_grid(mesh, details, mode, source, **kwargs):
    """Measure the tyre seat and every bore in a section of the exported STL."""
    tolerance = kwargs.get("tolerance", 0.09)
    pitch = details["pitch"] / 2
    depth = details["depth"]
    root = details.get("groove_root_mm", details["outside_mm"]) / 2
    expected = {(x, y): size for x, y, size in centred_grid(**details)}
    if (mesh.euler_number != 2 - 2 * len(expected)
            or not np.allclose(mesh.bounds[:, 2], (0, depth), atol=tolerance)):
        raise ValueError(f"Check thickness and through-hole count in {source}")
    # Sample just off the mid-plane to avoid coincident groove tessellation edges.
    section = trimesh.intersections.mesh_plane(mesh, [0, 0, 1], [0, 0, depth / 2 + .03])
    xy = section[:, :, :2].reshape(-1, 2)
    distance = np.linalg.norm(xy, axis=1)
    rim = distance > details["grid_limit_mm"] + tolerance
    if not rim.any() or np.max(np.abs(distance[rim] - root)) > tolerance:
        raise ValueError(f"Wrong rim or groove root in {source}")
    points = xy[~rim]
    centres = np.round(points / pitch) * pitch
    measured = set(map(tuple, np.unique(centres, axis=0)))
    if measured != set(expected) or expected.get((0, 0)) != "m6":
        raise ValueError(f"Check centred mounting grid in {source}")
    m6, m3 = (3.25, 1.8) if mode == "3dpr" else (3, 1.5)
    radii = np.where(np.all(centres % (2 * pitch) == 0, axis=1), m6, m3)
    if np.max(np.abs(np.linalg.norm(points - centres, axis=1) - radii)) > tolerance:
        raise ValueError(f"Check hole diameters in {source}")


def check_studio():
    folder = Path("presentation")
    data = json.loads((folder / "studio.json").read_bytes())
    inputs = data["inputs"]
    verify_hash(folder / "wheels.blend", data["scene"])
    verify_hash(folder / "wheels.png", data["image"])
    verify_hash(folder / "scripts/wheel_studio.py", inputs["script_sha256"])
    verify_hash(Path("working_hero.py"), inputs["adapter_sha256"])
    for model in inputs["models"].values():
        verify_hash(Path(model["source"]), model["sha256"])
    with Image.open(folder / "wheels.png") as image:
        if image.width != inputs["width"]:
            raise ValueError("Cover image width differs from the Blender job")
        image.verify()


def check_index(folder, expected, **kwargs):
    sliced = kwargs.get("slice_profiles", False)
    data = yaml.safe_load((folder / "plates.yaml").read_bytes())
    verify_hash(Path(data["template"]), data["template_sha256"])
    seen = []
    checks = {row["file"]: row for row in data.get("slice_validation", [])}
    for volume in data["files"]:
        file = folder / volume["file"]
        verify_hash(file, volume["sha256"])
        with ZipFile(file) as archive:
            if archive.testzip():
                raise ValueError(f"Corrupt 3MF {file}")
            model = ElementTree.fromstring(archive.read("Metadata/model_settings.config"))
            names = {o.get("id"): o.find("metadata[@key='name']").get("value")
                     for o in model.findall("object")}
            saved = [sorted(names[v.get("value")] for v in p.findall("model_instance/metadata[@key='object_id']"))
                     for p in model.findall("plate")]
            if saved != [sorted(v["name"] for v in p["objects"]) for p in volume["plates"]]:
                raise ValueError(f"Wrong physical objects in {file}")
        check = checks.get(file.name)
        if sliced and not check:
            raise ValueError(f"No slice results for {file}")
        if check and (check["sha256"] != volume["sha256"] or len(check["plates"]) != len(volume["plates"])):
            raise ValueError(f"Stale slice results for {file}")
        for number, plate in enumerate(volume["plates"], 1):
            identity = plate["part_id"]
            seen.append(identity)
            count = expected[identity]
            if number != plate["plate"] or count != len(plate["objects"]) or count != plate["printed_pieces"]:
                raise ValueError(f"Wrong plate or quantity in {file} for {identity}")
            design = Path("parts") / identity
            record = yaml.safe_load((design / "working.yaml").read_bytes())
            sources = [design / "3dpr_solidcraft.stl"]
            if record.get("assembly_required"):
                sources = [design / f"part_{s['index']}" / "3dpr.stl"
                           for s in record["oobb_details"]["printed_pieces"]]
            if (plate["source_stls"] != [p.as_posix() for p in sources]
                    or any(o["filament"] != 2 for o in plate["objects"])):
                raise ValueError(f"Wrong source for {identity}")
            for source, checksum in zip(sources, plate["source_sha256"], strict=True):
                verify_hash(source, checksum)
            if check:
                result = check["plates"][number - 1]
                if (result["objects"] != count or result["warnings"] or result["plate"] != number
                        or result["gcode_bytes"] <= 0 or result["filament_slots"] != [2] or result["filament_changes"]):
                    raise ValueError(f"Review slice results for {identity}")
    if seen != list(expected) or len(seen) != data["total_plates"]:
        raise ValueError(f"Plate order or selection differs from populate in {folder}")


def main(**kwargs):
    part_filter = kwargs.get("filter", "")
    expected = {}
    definitions = catalogue(filter=part_filter)
    renders = json.loads(Path("presentation/catalogue.json").read_bytes())["renders"]
    images = {(render["id"], render["variant"]): render for render in renders}
    pages = []
    for folder, part in records(filter=part_filter):
        identity = part["id"]
        source_record = yaml.safe_load((Path("parts_source")/identity/"working.yaml").read_bytes())
        if source_record != definitions[identity] or any(part.get(key)!=v for key,v in source_record.items()):
            raise ValueError(f"Repopulate and materialise {identity}")
        if bool(part["oobb_details"]["bearing"]) != bool(part.get("assembly_required")):
            raise ValueError(f"Check bearing guide declaration for {identity}")
        expected[identity] = part["copies"] * part["bodies_per_stl"]
        check_index(folder, {identity: expected[identity]}, **kwargs)
        ElementTree.parse(folder / "label_oomp.svg")
        leaf = leaf_path(part)
        pages.extend((folder / "README.md", folder / "README_AI.md", leaf / "README.md"))
        if part.get("assembly_required"):
            from working_verify import check_guide
            check_guide(folder.resolve(), part, **kwargs)
            pages.extend(folder.glob("part_*/README.md"))
        if part.get("fit", {}).get("first_layer_mm"):
            from working_shoulder import check
            check(folder, part, **kwargs)
        if (leaf / "oomp_id.txt").read_text().strip() != identity:
            raise ValueError(f"Wrong navigation ID at {leaf}")
        for mode in ("true", "3dpr"):
            manifest = json.loads((folder / f"{mode}_solidcraft_manifest.json").read_bytes())
            for entry in manifest["published_files"]:
                verify_hash(folder / entry["file"], entry["sha256"])
            render = images[identity, mode]
            source = folder / f"{mode}_solidcraft.stl"
            verify_hash(source, render["source_sha256"])
            verify_hash(Path(render["image"]), render["image_sha256"])
            with Image.open(render["image"]) as image:
                image.verify()
            if mode == "3dpr":
                verify_hash(leaf / source.name, render["source_sha256"])
            mesh = trimesh.load_mesh(source)
            if (not mesh.is_volume or mesh.body_count != part["bodies_per_stl"]
                    or abs(mesh.extents[1] - part["oobb_details"]["outside_mm"]) > 0.05):
                raise ValueError(f"Check wheel geometry in {source}")
            if part["oobb_details"].get("centred"):
                check_grid(mesh, part["oobb_details"], mode, source)
            if not (folder / f"{mode}.scad").stat().st_size:
                raise ValueError(f"Empty SCAD in {folder}")
    if not part_filter:
        check_studio()
        check_index(Path("output/main"), expected, **kwargs)
        pages.extend((Path("README.md"), Path("README_AI.md"), Path("output/main/README.md")))
        pages.extend(Path("navigation_oobb").rglob("README.md"))
        ids = [p.read_text().strip() for p in Path("navigation_oobb").rglob("oomp_id.txt")]
        if sorted(ids) != sorted(expected):
            raise ValueError("Navigation leaves differ from the active catalogue")
    for page in set(pages):
        text = page.read_text(encoding="utf-8")
        for link in re.findall(r'\]\(([^)]+)\)', text) + re.findall(r'src="([^"]+)"', text):
            if not link.startswith(("https://", "#")) and not (page.parent / unquote(link.split("#", 1)[0])).exists():
                raise ValueError(f"Broken link in {page}: {link}")
    print(f"Validated {len(expected)} designs, {sum(expected.values())} pieces and {len(set(pages))} pages.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--slice", action="store_true", dest="slice_profiles", help="Require saved slice results")
    parser.add_argument("--filter", default="")
    parser.add_argument("--scad", action="store_true", help="Recompile each isolated wheel piece")
    parser.add_argument("--browser", action="store_true", help="Check all offline guide pages at both widths")
    main(**vars(parser.parse_args()))
