"""Use the analytic SolidCraft STEP for wheels with coarse native tyre facets."""
from hashlib import sha256
import json
from tempfile import TemporaryDirectory
from pathlib import Path

import trimesh


def refine(folder, mode, manifest, **kwargs):
    linear = kwargs.get("linear_deflection_mm", 0.025)
    angular = kwargs.get("angular_deflection_rad", 0.22)
    step = folder / f"{mode}.step"
    stl = folder / f"{mode}_solidcraft.stl"
    report = folder / f"{mode}_solidcraft_measurements.json"
    settings = dict(source=step.name, step_sha256=sha256(step.read_bytes()).hexdigest(),
                    linear_deflection_mm=linear, angular_deflection_rad=angular)
    if manifest.get("step_meshing") == settings:
        return

    from OCP.STEPControl import STEPControl_Reader
    from OCP.BRepMesh import BRepMesh_IncrementalMesh
    from OCP.StlAPI import StlAPI_Writer

    reader = STEPControl_Reader()
    reader.ReadFile(str(step))
    if not reader.TransferRoots():
        raise ValueError(f"Cannot import {step}")
    shape = reader.OneShape()
    if not BRepMesh_IncrementalMesh(shape, linear, False, angular, False).IsDone():
        raise ValueError(f"Cannot mesh {step}")
    with TemporaryDirectory(dir=folder) as scratch:
        candidate = Path(scratch) / "wheel.stl"
        writer = StlAPI_Writer()
        writer.ASCIIMode = False
        if not writer.Write(shape, str(candidate)):
            raise ValueError(f"Cannot write {candidate}")
        mesh = trimesh.load_mesh(candidate)
        if not mesh.is_volume or mesh.body_count != 1:
            raise ValueError(f"Check STEP triangulation for {step}")
        measurements = json.loads(report.read_bytes())
        export = measurements["stl_export"]
        export["method"] = "solidcraft_step_ocp"
        export["final_mesh"] = dict(watertight=bool(mesh.is_watertight),
                                    winding_consistent=bool(mesh.is_winding_consistent),
                                    positive_volume=bool(mesh.volume > 0), triangles=len(mesh.faces),
                                    solid_count=mesh.body_count, bounds_mm=mesh.bounds.tolist(),
                                    volume_mm3=float(mesh.volume))
        candidate.replace(stl)
    report.write_text(json.dumps(measurements, indent=2) + "\n", encoding="utf-8")
    manifest["step_meshing"] = settings
    hashes = {p.name: sha256(p.read_bytes()).hexdigest() for p in (report, stl)}
    for entry in manifest["artifacts"]:
        if entry["format"] == "stl":
            entry["sha256"] = hashes[stl.name]
    for entry in manifest["published_files"]:
        if entry["file"] in hashes:
            entry["sha256"] = hashes[entry["file"]]
