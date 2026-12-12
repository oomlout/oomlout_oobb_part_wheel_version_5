"""Render the two native wheel variants using the OOBB catalogue studio style."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont
import yaml
from working_oomp_populate import catalogue

ROOT = Path(__file__).resolve().parent
WORKER = ROOT / "presentation/scripts/render_catalogue.py"
VARIANTS = (("3dpr", "Print-adjusted"), ("true", "Nominal"))
SHEET_VERSION = 5


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def dimensions(source):
    """Measure the exported binary mesh, not dimensions inferred from its ID."""
    with source.open("rb") as stream:
        header = stream.read(84)
    count = int.from_bytes(header[80:84], "little")
    if count == 0 or source.stat().st_size != 84 + count * 50:
        raise ValueError(f"Expected a nonempty binary STL: {source}")
    dtype = np.dtype([("normal", "<f4", (3,)), ("vertices", "<f4", (3, 3)), ("attribute", "<u2")])
    vertices = np.fromfile(source, dtype=dtype, offset=84)["vertices"].reshape(-1, 3)
    if not np.isfinite(vertices).all():
        raise ValueError(f"Nonfinite STL coordinates: {source}")
    return [round(float(v), 3) for v in np.ptp(vertices, axis=0)]


def valid_png(path, size):
    try:
        with Image.open(path) as image:
            if image.size != size:
                return False
            image.verify()
        return True
    except (OSError, ValueError):
        return False


def font(size):
    for path in (Path("C:/Windows/Fonts/segoeui.ttf"), Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")):
        if path.exists():
            return ImageFont.truetype(str(path), size)
    return ImageFont.load_default(size=size)


def sheet(cache, destination, label, size, details):
    canvas = Image.new("RGB", (1600, 1000), "#f6f4ef")
    for i, view in enumerate(("angle", "top")):
        with Image.open(cache / (view + ".png")) as source:
            image = source.convert("RGBA").resize((720, 720), Image.Resampling.LANCZOS)
        canvas.paste(image, (40 + 800 * i, 105), image)
    draw = ImageDraw.Draw(canvas)
    draw.text((48, 35), label, fill="#243a3b", font=font(38))
    draw.text((48, 850), "Wheel profile", fill="#3b4b4b", font=font(26))
    draw.text((848, 850), "STL layout from above", fill="#3b4b4b", font=font(26))
    extent = " × ".join(f"{v:g}" for v in size)
    draw.text((48, 904), f"STL dimensions    {extent} mm", fill="#243a3b", font=font(26))
    bearing = details["bearing"]
    fit = f"{bearing} bearing" if bearing else "314 O-ring"
    if details.get("centred"):
        tyre = f'AS568-{details["oring_type"]}' if details["groove"] else "smooth rim"
        fit = f"M6 axle    /    {tyre}"
    draw.text((848, 904), f'{details["outside_mm"]:g} mm rim    /    {fit}', fill="#243a3b", font=font(26))
    draw.text((48, 955), "AI-generated CAD illustration. Errors possible.", fill="#616966", font=font(21))
    temporary = destination.with_suffix(".tmp")
    canvas.save(temporary, format="PNG", optimize=True)
    os.replace(temporary, destination)


def find_blender(value=None):
    executable = value or os.environ.get("BLENDER_EXE") or shutil.which("blender")
    if executable:
        return executable
    candidates = sorted(Path("C:/Program Files/Blender Foundation").glob("Blender */blender.exe"), reverse=True)
    if candidates:
        return str(candidates[0])
    raise FileNotFoundError("Blender is required; set BLENDER_EXE or add Blender to PATH")


def reusable(record, previous, root):
    return (previous is not None and previous.get("key") == record["key"]
            and previous.get("sheet_version") == SHEET_VERSION
            and valid_png(root / record["image"], (1600, 1000))
            and previous.get("image_sha256") == sha(root / record["image"]))


def main(**kwargs):
    part_filter = kwargs.get("filter", "")
    force = kwargs.get("force", False)
    blender = kwargs.get("blender")
    root = kwargs.get("root", ROOT)
    workers = kwargs.get("workers", 2)
    root = Path(root).resolve()
    executable = find_blender(blender)
    version = subprocess.check_output([executable, "--version"], text=True).splitlines()[0]
    worker_hash = sha(WORKER)
    manifest_path = root / "presentation/catalogue.json"
    previous = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    old = {r["source"]: r for r in previous.get("renders", [])}
    cache = root / "build/presentation"
    cache.mkdir(parents=True, exist_ok=True)
    records, pending, jobs = [], [], {}
    selected = [root / "parts" / identity / "working.yaml" for identity in catalogue(filter=part_filter)]
    for metadata in selected:
        part = yaml.safe_load(metadata.read_text(encoding="utf-8"))
        if part["id"] != metadata.parent.name:
            raise ValueError(f"Part ID does not match folder: {metadata}")
        for mode, variant in VARIANTS:
            source = metadata.parent / f"{mode}_solidcraft.stl"
            source_hash = sha(source)
            details = part["oobb_details"]
            label = f"{part['name_proper']}   ·   {variant}"
            key = hashlib.sha256((source_hash + worker_hash + version + label + str(details)).encode()).hexdigest()[:24]
            destination = metadata.parent / f"{mode}_presentation.png"
            record = dict(id=part["id"], variant=mode, source=source.relative_to(root).as_posix(),
                          source_sha256=source_hash, image=destination.relative_to(root).as_posix(),
                          dimensions_mm=dimensions(source), key=key, sheet_version=SHEET_VERSION,
                          renderer_sha256=worker_hash, blender=version)
            if not force and reusable(record, old.get(record["source"]), root):
                record["image_sha256"] = old[record["source"]]["image_sha256"]
            else:
                directory = cache / key
                directory.mkdir(exist_ok=True)
                if force or not all(valid_png(directory / f"{v}.png", (1000, 1000)) for v in ("angle", "top")):
                    jobs[key] = dict(source=str(source), directory=str(directory), key=key, details=details)
                pending.append((record, directory, destination, label, details))
            records.append(record)
    print(f"Presentation: {len(selected)} parts, {len(records)} sheets, {len(jobs)} meshes need rendering", flush=True)
    if jobs:
        count = max(1, min(int(workers), 2, len(jobs)))
        def run_batch(index):
            jobs_path = cache / f"jobs-{index}.json"
            write_json(jobs_path, list(jobs.values())[index::count])
            log_path = cache / f"blender-{index}.log"
            with log_path.open("w", encoding="utf-8") as log:
                result = subprocess.run([executable, "--background", "--python-exit-code", "1",
                                         "--python", str(WORKER), "--", str(jobs_path)],
                                        stdout=log, stderr=subprocess.STDOUT)
            if result.returncode:
                raise RuntimeError(f"Blender failed ({result.returncode}); see {log_path}")
        with ThreadPoolExecutor(max_workers=count) as pool:
            list(pool.map(run_batch, range(count)))
    for index, (record, directory, destination, label, details) in enumerate(pending, 1):
        if not all(valid_png(directory / f"{v}.png", (1000, 1000)) for v in ("angle", "top")):
            raise ValueError(f"Incomplete rendered views: {directory}")
        sheet(directory, destination, label, record["dimensions_mm"], details)
        record["image_sha256"] = sha(destination)
        if index % 20 == 0:
            print(f"Published {index}/{len(pending)} sheets", flush=True)
    # Keep unrelated records during filtered builds; remove stale records on full builds.
    if part_filter:
        replaced = {r["source"] for r in records}
        records += [r for r in old.values() if r["source"] not in replaced]
    write_json(manifest_path, dict(schema=1, renders=sorted(records, key=lambda r: r["source"])))
    print(f"Presentation complete: {len(selected)} parts", flush=True)
    return records


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="", help="Part ID substring; default all active parts")
    parser.add_argument("--force", action="store_true", help="Refresh even unchanged renders")
    parser.add_argument("--blender")
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    args = parser.parse_args()
    main(**vars(args))
