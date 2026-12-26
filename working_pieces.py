"""Identify each print at its declared station before making individual files."""
from pathlib import Path
import json

import numpy as np
import trimesh

import working_printed_pieces as printed
from working_oomp import records

ROOT = Path(__file__).resolve().parent


def selected(**kwargs):
    token = kwargs.get("filter", "")
    for folder, part in records(filter=token):
        if part.get("assembly_required"):
            yield folder.resolve(), part


def stations(folder, part, **kwargs):
    filename = kwargs.get("filename", "3dpr_solidcraft.stl")
    tolerance = kwargs.get("tolerance", .01)
    d = part["oobb_details"]
    bodies = list(trimesh.load_mesh(folder / filename).split(only_watertight=False))
    if len(bodies) != part["bodies_per_stl"] or not all(mesh.is_volume for mesh in bodies):
        raise ValueError(f"Unexpected bodies in {folder / filename}")
    if not part.get("assembly_required"):
        if len(bodies) != 1 or part["copies"] != 1:
            raise ValueError(f"Missing piece assignments for {folder}")
        yield None, bodies[0]
        return
    specs = d["printed_pieces"]
    if [s["role"] for s in specs] != (["lower", "upper"] if d["roller"] or d["split"] else ["body"]):
        raise ValueError(f"Check the two sides of {folder}")
    uses = [0] * len(bodies)
    for spec in specs:
        x = spec["centre_x_mm"]
        matches = [i for i, m in enumerate(bodies) if abs(m.bounds[:, 0].mean()-x) < tolerance]
        if len(matches) != 1:
            raise ValueError(f"Expected one print at {x} mm in {folder}")
        i = matches[0]
        uses[i] += 1
        m = bodies[i].copy()
        if (abs(m.bounds[0, 2]) > tolerance or abs(m.bounds[:, 1].mean()) > tolerance
                or not np.allclose(m.extents[:2], d["outside_mm"], atol=tolerance)):
            raise ValueError(f"Check print orientation or diameter in {folder}")
        if spec["plate"] != 1 or spec["slot"] != 2:
            raise ValueError(f"Check P1S assignments in {folder}")
        yield spec, m
    if any(n != part["copies"] for n in uses):
        raise ValueError(f"Station reuse differs from the wheel BOM in {folder}")


def local_mesh(spec, body):
    return body.copy().apply_translation([-spec["centre_x_mm"], 0, 0])


def export(folder, part, **kwargs):
    specs = part["oobb_details"]["printed_pieces"]
    printed.describe(folder, specs)
    seen = set()
    for spec, body in list(stations(folder, part)):
        stem = spec.get("source", "3dpr_" + spec["role"])
        if stem != ("3dpr_half" if part["oobb_details"]["roller"] else "3dpr_" + spec["role"]):
            raise ValueError(f"Check wheel source stem in {folder}")
        if stem in seen:
            continue
        seen.add(stem)
        mesh = local_mesh(spec, body)
        path = folder / stem
        mesh.export(path.with_suffix(".stl"))
        vertices = json.dumps(mesh.vertices.tolist(), separators=(",", ":")).replace("],[", "],\n[")
        faces = json.dumps(mesh.faces[:, ::-1].tolist(), separators=(",", ":")).replace("],[", "],\n[")
        code = (f"// {part['id']} / {stem} in mm. Edit the parent definition to change dimensions.\n"
                f"polyhedron(points=[\n{vertices[1:-1]}\n], faces=[\n{faces[1:-1]}\n], convexity=24);\n")
        path.with_suffix(".scad").write_text(code, encoding="utf8", newline="\n")
    return printed.publish(folder, specs, **kwargs)


def main(**kwargs):
    for folder, part in selected(**kwargs):
        export(folder, part, **kwargs)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    main(**vars(parser.parse_args()))
