"""Build editable P1S plates from the individual production meshes."""
import argparse
from pathlib import Path
import sys

import trimesh

from working_oomp import records

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "components/print_profiles"))
from print_projects import publish_print_projects, slice_print_projects
from project_summary import SummaryPlate


def print_plate(folder, part, **kwargs):
    filename = kwargs.get("filename", "3dpr_solidcraft.stl")
    filament = kwargs.get("filament", 2)  # Teal in the shared P1S template.
    large_centre = kwargs.get("large_centre", (133, 128, 0))
    source = folder / filename
    mesh = trimesh.load_mesh(source)
    bodies = sorted(mesh.split(only_watertight=False), key=lambda body: body.centroid[0])
    if len(bodies) != part["bodies_per_stl"] or not all(body.is_volume for body in bodies):
        raise ValueError(f"Unexpected body count or open mesh in {source}")
    title = part["name_proper"]
    details = part["oobb_details"]
    pieces = []
    for _ in range(part["copies"]):
        for body in bodies:
            pieces.append((f"{title} · {len(pieces) + 1}", body.copy()))
    note = "Print one wheel with the flat face down."
    if details["roller"]:
        note = "Print both copies with the wide faces down."
    elif details["split"]:
        note = "Print the matched pair with the bearing pockets facing up."
    elif details["bearing"]:
        note = "Keep the open bearing seat facing up."
    # At 224 mm the centred bounding box overlaps the P1S front-left exclusion.
    # Move the unscaled STL 5 mm right, retaining the normal bed checks.
    offset = details.get("centred", False) and details["outside_mm"] > 220
    if offset:
        pieces[0][1].apply_translation(large_centre)
        note += " Keep the supplied offset to clear the P1S exclusion area."
    return SummaryPlate(
        part_id=part["id"], name=title, pieces=pieces,
        source_stls=[source.as_posix()], notes=note,
        filaments=[filament] * len(pieces), keep_layout=details["split"] or offset,
        center_layout=not offset,
    )


def main(**kwargs):
    part_filter = kwargs.get("filter", "")
    slice_profiles = kwargs.get("slice_profiles", False)
    template = kwargs.get("template", ROOT / "source_file/print_profiles/default.3mf")
    plates = []
    for folder, part in records(filter=part_filter):
        plates.append(print_plate(folder, part, **kwargs))
    indexes = publish_print_projects(
        repo_root=ROOT, title="OOBB wheels", plates=plates, template=template,
        description="One wheel per plate, including both halves of each split wheel or extrusion roller.",
        full_catalogue=not part_filter,
    )
    if slice_profiles:
        slice_print_projects(indexes)
    return indexes


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--filter", default="")
    parser.add_argument("--slice", action="store_true", dest="slice_profiles")
    main(**vars(parser.parse_args()))
