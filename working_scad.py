"""One wheel recipe for editable OpenSCAD and native SolidCraft."""
import math
import shutil
import subprocess


def join_holes(**kwargs):
    x0 = kwargs.get("x0", 0)
    side = kwargs.get("side", 1)
    pitch = kwargs.get("pitch", 15)
    height = kwargs.get("height", 4.5)
    radius = kwargs.get("radius", 22)
    printing = kwargs.get("mode", "3dpr") == "3dpr"
    add = kwargs["add"]
    step = pitch / 2
    m3 = 1.8 if printing else 1.5
    m6 = 3.25 if printing else 3
    # Filter the two concentric OOBB grids once. Retain the larger hole at overlaps.
    limit = int(radius / step)
    for i in range(-limit, limit + 1):
        for j in range(-limit, limit + 1):
            distance = math.hypot(i, j) * step
            large = i % 2 == 0 and j % 2 == 0 and distance <= radius + 0.5 - step
            if distance < pitch or (not large and distance > radius + 0.5 - step / 2 - 1.5):
                continue
            joint = sorted((abs(i), abs(j))) == [1, 2] and i * j == (2 if abs(i) == 2 else -2)
            x, y = x0 + i * step, j * step * side
            add("cylinder", [x, y, -1], r=m6 if large else (1.8 if joint else m3), h=height + 2)
            if not joint:
                continue
            # Turning the second half over puts each screw opposite its nut.
            if (abs(i) == 2) == (side == 1):
                angle = 30 if side == 1 else 0
                add("polyg", [x, y, -0.1], r=3.462 if printing else 3.1735,
                    sides=6, h=2.6, rot=[0, 0, angle])
                if printing:
                    # Two shallow steps bridge the roof of each hexagonal recess.
                    # Overlap the cutters by 0.01 mm to avoid a coincident roof.
                    for z, length in ((2.49, 6.5), (2.79, 3.5)):
                        a = math.radians(angle)
                        dx = -1.75 * math.cos(a) + length / 2 * math.sin(a)
                        dy = -1.75 * math.sin(a) - length / 2 * math.cos(a)
                        add("cube", [x + dx, y + dy, z], size=[3.5, length, 0.31], rot=[0, 0, angle])
            else:
                # Extend the same cone past the shaft to avoid coincident cutter edges.
                head = 3.6 if printing else 2.9
                sink = 1.9 if printing else 1.7
                slope = (head - m3) / sink
                add("cylinder", [x, y, -0.1], r1=head + slope * 0.1,
                    r2=m3 - slope * 0.2, h=sink + 0.3)


def centred_grid(**kwargs):
    """Generate integer half-pitch offsets from the axle, even on even wheels."""
    pitch = kwargs.get("pitch", 15)
    limit = kwargs.get("grid_limit_mm", 12.5)
    step = pitch / 2
    count = math.floor(limit / step)
    for i in range(-count, count + 1):
        for j in range(-count, count + 1):
            large = i % 2 == 0 and j % 2 == 0
            # Clip using print radii for both modes so the pattern stays identical.
            radius = 3.25 if large else 1.8
            if math.hypot(i, j) * step + radius <= limit:
                yield i * step, j * step, "m6" if large else "m3"


def get_wheel(thing, **kwargs):
    mode = kwargs.get("mode", "3dpr")
    depth = kwargs.get("depth", 9)
    radius = kwargs.get("outside_mm", 44) / 2
    split = kwargs.get("split", True)
    groove = kwargs.get("groove", 5)
    roller = kwargs.get("roller", False)
    bearing = kwargs.get("bearing", "606")
    ring = kwargs.get("oring_type", "")
    pitch = kwargs.get("pitch", 15)
    land = kwargs.get("land", 6)
    taper = kwargs.get("taper", 4)
    centred = kwargs.get("centred", False)
    groove_root = kwargs.get("groove_root_mm", 2 * radius - groove + 2)
    printing = mode == "3dpr"

    def add(shape, pos, typ="negative", **fields):
        component = dict(shape=shape, type=typ, pos=pos, **fields)
        if "scad" in thing:
            thing["scad"].append(component)
        else:
            import oobb
            oobb.append_full(thing, **component)

    height = depth / 2 if split or roller else depth
    if bearing == "606":
        seat = 8.575 if printing else 8.5
        bore = 7.2875 if printing else 7.25
        width = 6
    elif bearing == "696":
        seat = 7.55 if printing else 7.5
        bore = 5.775 if printing else 5.75
        width = 5
    elif bearing or (not ring and not centred):
        raise ValueError(f"Unsupported bearing {bearing!r}")

    for side in ((1, -1) if split else (1,)):
        x = 0 if side == 1 else 2 * radius + 1 + pitch
        if roller:
            # One half per STL, flat mating face on the bed. Use two per roller.
            add("cylinder", [x, 0, 0], "positive", r=radius, h=land / 2)
            add("cylinder", [x, 0, land / 2], "positive",
                r1=radius, r2=radius - taper, h=height - land / 2)
        else:
            add("cylinder", [x, 0, 0], "positive", r=radius, h=height)
        if centred:
            for hx, hy, size in centred_grid(**kwargs):
                add("oobb_hole", [hx, hy, 0], depth=depth, radius_name=size,
                    native_hole_array=True, mode=mode)
        if bearing:
            shoulder = height - width if roller else (depth - width) / 2
            add("cylinder", [x, 0, -1], r=bore, h=height + 2)
            add("cylinder", [x, 0, shoulder], r=seat, h=height - shoulder + 1)
        if split:
            join_holes(add=add, x0=x, side=side, pitch=pitch, height=height, radius=radius, mode=mode)
        # Cut the rim last so the small bridge tools meet a cylindrical wall.
        if groove and not roller:
            add("oring", [x, 0, depth / 2], id=groove_root / 2 if ring else radius - groove / 2, depth=groove)


def scad_line(item):
    shape = item["shape"]
    prefix = f"translate({item['pos']}) "
    if "rot" in item:
        prefix += f"rotate({item['rot']}) "
    if shape == "oobb_hole":
        printing = item["mode"] == "3dpr"
        radius = (3.25 if printing else 3) if item["radius_name"] == "m6" else (1.8 if printing else 1.5)
        return prefix + f"translate([0,0,-1]) cylinder(h={item['depth'] + 2}, r={radius}, $fn=64);"
    if shape == "oring":
        minor = item["depth"] / 2
        return prefix + f"rotate_extrude() translate([{item['id'] + minor}, 0]) circle(r={minor}, $fn=96);"
    if shape == "cube":
        return prefix + f"cube({item['size']});"
    sizes = ", ".join(f"{key}={item[key]}" for key in ("h", "r", "r1", "r2") if key in item)
    if shape == "polyg":
        sizes += f", $fn={item['sides']}"
    return prefix + f"cylinder({sizes});"


def main(**kwargs):
    part_filter = kwargs.get("filter", "")
    modes = kwargs.get("modes", ("true", "3dpr"))
    export_stl = kwargs.get("typ", "") == "all"
    facets = kwargs.get("facets", 144)
    from working_oomp import records
    for folder, part in records(filter=part_filter):
        details = part["oobb_details"]
        if not details["run_scad"]:
            continue
        for mode in modes:
            thing = {"scad": []}
            get_wheel(thing, mode=mode, **details)
            lines = [f"// {part['id']} ({mode}, mm)", f"$fn = {facets};", "difference() {", "  union() {"]
            for sign in ("positive", "negative"):
                for item in thing["scad"]:
                    if item["type"] == sign:
                        lines.append("    " + scad_line(item))
                if sign == "positive":
                    lines.append("  }")
            lines.append("}")
            source = folder / f"{mode}.scad"
            source.write_text("\n".join(lines) + "\n", encoding="utf-8")
            if export_stl:
                subprocess.run([shutil.which("openscad") or "openscad", "--export-format", "binstl",
                                "-o", str(source.with_suffix(".stl")), str(source)], check=True)


if __name__ == "__main__":
    main()
