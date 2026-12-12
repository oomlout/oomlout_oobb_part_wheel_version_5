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
