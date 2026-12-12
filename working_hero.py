"""Assemble a photographed-style Blender catalogue cover from production STLs."""
import argparse
import json
import subprocess
from pathlib import Path

from working_oomp import records
from working_presentation import find_blender, sha, write_json

ROOT = Path(__file__).resolve().parent
SCRIPT = ROOT / "presentation/scripts/wheel_studio.py"


def main(**kwargs):
    preview = kwargs.get("preview", False)
    force = kwargs.get("force", False)
    width = kwargs.get("width", 1050 if preview else 2400)
    samples = kwargs.get("samples", 8 if preview else 96)
    blender = find_blender(kwargs.get("blender"))
    out = ROOT / ("build/hero" if preview else "presentation")
    out.mkdir(exist_ok=True, parents=True)
    cache = ROOT / "build/hero"
    cache.mkdir(exist_ok=True, parents=True)
    required = ("8u_ring", "6u_ring", "5u_smooth", "4u_ring", "3u_smooth",
                "2u_smooth", "2u_ring", "split", "roller")
    models = {}
    for folder, part in records():
        d = part["oobb_details"]
        if d.get("centred"):
            name = f'{d["diameter"]}u_' + ("ring" if d["groove"] else "smooth")
        elif d["split"] and d["diameter"] == 5 and d["groove"]:
            name = "split"
        elif d["roller"] and d["outside_mm"] == 29:
            name = "roller"
        else:
            continue
        if name not in required:
            continue
        mesh = folder / "3dpr_solidcraft.stl"
        if preview and not mesh.exists():
            mesh = folder / "3dpr.stl"
        models[name] = dict(source=mesh.as_posix(), sha256=sha(mesh), details=d)
    missing = set(required) - models.keys()
    if missing:
        raise ValueError(f"Update the Blender scene for missing wheels {sorted(missing)}")
    spec = dict(models=models, width=width, samples=samples, script_sha256=sha(SCRIPT), adapter_sha256=sha(Path(__file__)))
    manifest = out / "studio.json"
    scene = out / "wheels.blend"
    image = out / "wheels.png"
    if manifest.exists() and not force and scene.exists() and image.exists():
        previous = json.loads(manifest.read_bytes())
        if (previous["inputs"] == spec and previous["scene"] == sha(scene) and previous["image"] == sha(image)):
            return
    job = cache / "studio_job.json"
    write_json(job, dict(spec, directory=str(out), root=str(ROOT)))
    log = cache / "studio.log"
    with log.open("w", encoding="utf-8") as stream:
        result = subprocess.run([blender, "--background", "--factory-startup", "--python-exit-code", "1",
                                 "--python", str(SCRIPT), "--", str(job)], stdout=stream, stderr=subprocess.STDOUT)
    if result.returncode:
        raise RuntimeError(f"Blender studio failed. See {log}")
    write_json(manifest, dict(inputs=spec, scene=sha(scene), image=sha(image)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", action="store_true")
    parser.add_argument("--force", action="store_true")
    main(**vars(parser.parse_args()))
