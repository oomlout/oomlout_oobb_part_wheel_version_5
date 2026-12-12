"""The active wheel catalogue. Keep the published OOBB IDs stable."""
from pathlib import Path
import sys
import re

import yaml

ROOT = Path(__file__).resolve().parent
sys.path.append(str(ROOT.parent / "oomlout_oomp_version_5"))
from oomp_populate_helper import build_oomp_id, write_extras

ROLLER = "bearing_twenty_twenty_aluminium_extrusion"


def wheel(**kwargs):
    diameter = kwargs.get("diameter", 3)
    depth = kwargs.get("depth", 9)
    bearing = str(kwargs.get("bearing", "606"))
    extra = kwargs.get("extra", "")
    ring = kwargs.get("oring_type", "")
    pitch = kwargs.get("pitch", 15)
    groove = kwargs.get("groove", 5)
    roller = extra == ROLLER
    split = bool(bearing) and not roller and diameter >= 3
    outside = diameter if roller else diameter * pitch - 1
    if ring:
        # A legacy 314 wheel uses the tight O-ring radius and a 1 mm setback.
        groove = kwargs.get("groove", 5.33)
        outside = 2 * kwargs.get("ring_radius", 10.21) + groove - 2
    if roller or extra == "no_tire":
        groove = 0

    label = f"{outside:g} mm grooved wheel"
    if roller:
        label = f"{outside:g} mm extrusion roller ({bearing})"
    elif ring:
        label = f"{outside:g} mm O-ring wheel ({ring})"
    elif not groove:
        label = f"{outside:g} mm plain wheel"

    details = {
        "oobb_type": "wheel",
        "oobb_name": "wheel",
        "run_scad": True,
        "run_solidcraft": True,
        "diameter": diameter,
        "outside_mm": round(outside, 5),
        "depth": depth,
        "bearing": bearing,
        "extra": extra,
        "oring_type": ring,
        "pitch": pitch,
        "groove": groove,
        "split": split,
        "roller": roller,
    }
    return {
        "taxonomy_1": "oobb",
        "taxonomy_2": "part",
        "taxonomy_3": "wheel",
        "taxonomy_4": f"{diameter:g}_diameter".replace(".", "d"),
        "taxonomy_5": f"{depth:g}_mm_depth".replace(".", "d"),
        "taxonomy_6": f"{bearing}_bearing" if bearing else f"{ring}_oring_type",
        "taxonomy_7": f"{extra}_extra" if extra else "",
        "oobb_type": "wheel",
        "oobb_details": details,
        "name_proper": label,
        "bodies_per_stl": 2 if split else 1,
        "copies": 2 if roller else 1,
    }


def plain_wheel(**kwargs):
    """Centred M6 axle, with the same mounting grid for either rim."""
    diameter = kwargs.get("diameter", 2)
    depth = kwargs.get("depth", 6)
    pitch = kwargs.get("pitch", 15)
    ring = kwargs.get("oring_type", "")
    ring_id = kwargs.get("ring_id", 0)
    section = kwargs.get("section", 5.33)
    outside = diameter * pitch - 1
    root = kwargs.get("root", round(outside - section + 2, 2))
    wall = kwargs.get("wall", 1)
    if ring and not (0 < ring_id < root < outside and root / ring_id <= 1.05):
        raise ValueError(f"Check AS568-{ring} stretch on wheel {diameter}")
    style = "grooved" if ring else "smooth"
    details = {
        "oobb_type": "wheel",
        "oobb_name": "wheel",
        "run_scad": True,
        "run_solidcraft": True,
        "diameter": diameter,
        "outside_mm": outside,
        "depth": depth,
        "bearing": "",
        "extra": "plain",
        "oring_type": ring,
        "pitch": pitch,
        "groove": section if ring else 0,
        "split": False,
        "roller": False,
        "centred": True,
        "grid_limit_mm": root / 2 - wall,
    }
    if ring:
        details["ring_id_mm"] = ring_id
        details["groove_root_mm"] = root
        details["stretch_percent"] = round(100 * (root / ring_id - 1), 2)
    return {
        "taxonomy_1": "oobb",
        "taxonomy_2": "part",
        "taxonomy_3": "wheel",
        "taxonomy_4": f"{diameter}_diameter",
        "taxonomy_5": f"{depth}_mm_depth",
        "taxonomy_6": "plain_m6",
        "taxonomy_7": f"{ring}_oring_type" if ring else "smooth",
        "oobb_type": "wheel",
        "oobb_details": details,
        "name_proper": f"{diameter} unit {style} wheel ({outside} mm)",
        "bodies_per_stl": 1,
        "copies": 1,
    }


def ring_sizes(**kwargs):
    # Parker O-Ring Guide PTD 5712, AS568 300 series. IDs in mm.
    # Explicit roots on sizes 2, 3, 4 and 6 give clearance and positive stretch.
    ddict_sizes = []
    ddict_sizes.append(dict(diameter=2, oring_type="319", ring_id=26.34, root=27))
    ddict_sizes.append(dict(diameter=3, oring_type="326", ring_id=40.64, root=41.5))
    ddict_sizes.append(dict(diameter=4, oring_type="330", ring_id=53.34, root=55))
    ddict_sizes.append(dict(diameter=5, oring_type="335", ring_id=69.22))
    ddict_sizes.append(dict(diameter=6, oring_type="339", ring_id=81.92, root=85))
    ddict_sizes.append(dict(diameter=7, oring_type="344", ring_id=97.79))
    ddict_sizes.append(dict(diameter=8, oring_type="349", ring_id=113.67))
    ddict_sizes.append(dict(diameter=9, oring_type="353", ring_id=126.37))
    ddict_sizes.append(dict(diameter=10, oring_type="358", ring_id=142.24))
    ddict_sizes.append(dict(diameter=11, oring_type="362", ring_id=158.12))
    ddict_sizes.append(dict(diameter=12, oring_type="364", ring_id=170.82))
    ddict_sizes.append(dict(diameter=13, oring_type="366", ring_id=183.52))
    ddict_sizes.append(dict(diameter=14, oring_type="369", ring_id=202.57))
    ddict_sizes.append(dict(diameter=15, oring_type="371", ring_id=215.27))
    return ddict_sizes


def catalogue(**kwargs):
    part_filter = kwargs.get("filter", "")
    ddict_parts = []
    ddict_parts.append(wheel(diameter=1, depth=6, bearing="", oring_type="314"))
    ddict_parts.append(wheel(diameter=1.75, depth=7.5, bearing="606"))
    ddict_parts.append(wheel(diameter=3, depth=9, bearing="606"))
    ddict_parts.append(wheel(diameter=3, depth=9, bearing="606", extra="no_tire"))
    ddict_parts.append(wheel(diameter=5, depth=9, bearing="606"))
    ddict_parts.append(wheel(diameter=5, depth=9, bearing="606", extra="no_tire"))
    ddict_parts.append(wheel(diameter=24, depth=10.2, bearing="696", extra=ROLLER))
    ddict_parts.append(wheel(diameter=24, depth=15, bearing="606", extra=ROLLER))
    ddict_parts.append(wheel(diameter=29, depth=15, bearing="606", extra=ROLLER))

    for size in ring_sizes():
        ddict_parts.append(plain_wheel(**dict(size, oring_type="")))
        ddict_parts.append(plain_wheel(**size))

    manual = Path("working_manual.yaml")
    if manual.exists():
        for option in yaml.safe_load(manual.read_text(encoding="utf-8"))["options"]:
            ddict_parts.append(wheel(**option))

    selected = {}
    for part in ddict_parts:
        identity = build_oomp_id(part)
        if not re.fullmatch(r"oobb_part_wheel_[a-z0-9_]+", identity):
            raise ValueError(f"Invalid wheel taxonomy {identity!r}")
        if identity in selected:
            raise ValueError(f"Duplicate wheel ID {identity}")
        if part_filter in identity:
            selected[identity] = part
    if not selected:
        raise ValueError(f"No wheel matches {part_filter!r}")
    return selected


def main(**kwargs):
    selected = catalogue(**kwargs)
    write_extras(list(selected.values()))
    print(f"Populated {len(selected)} wheel records")


if __name__ == "__main__":
    main()
