"""Build compact wheel READMEs and the taxonomy browser from the active records."""
from collections import defaultdict
import os
from pathlib import Path
import re
import shutil

from PIL import Image
import yaml

from working_oomp import records
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent / "components/print_profiles"))
from print_project_readmes import render_part_print_summary, catalogue_readme

ROOT = Path(__file__).resolve().parent
NAV = Path("navigation_oobb")
INDEX = NAV / "oobb/part/wheel"
NOTICE = "AI-generated CAD images and instructions. Errors possible."
ORIGIN = ("This is an entirely AI-generated coding project. The source code is largely unreadable by humans, "
          "but usable generated files are included. It is published so others can use their own AI tools "
          "to understand, modify and regenerate the design.")
START = "<!-- oobb-presentation:start -->"
END = "<!-- oobb-presentation:end -->"


def write_page(folder, lines):
    page = folder / "README.md"
    old = page.read_text(encoding="utf-8") if page.exists() else ""
    body = START + "\n" + "\n".join(lines).strip() + "\n" + END
    if START in old or END in old:
        if old.count(START) != 1 or old.count(END) != 1 or old.index(START) > old.index(END):
            raise ValueError(f"Malformed presentation block in {page}")
        body = old[:old.index(START)] + body + old[old.index(END) + len(END):]
    elif old:
        body += "\n\n" + old
    page.write_text(body.rstrip() + "\n", encoding="utf-8")


def relative(target, folder):
    return Path(os.path.relpath(target, folder)).as_posix()


def leaf_path(part):
    # The terminal directory also distinguishes the standard wheel from no_tire.
    segments = [part[f"taxonomy_{n}"] for n in range(1, 16) if part.get(f"taxonomy_{n}")]
    if not all(re.fullmatch(r"[a-z0-9_]+", segment) for segment in segments):
        raise ValueError(f"Invalid wheel taxonomy {segments}")
    return NAV.joinpath(*segments, "part")


def describe(part):
    d = part["oobb_details"]
    if d["roller"]:
        summary = f'A tapered roller for 20 × 20 mm aluminium extrusion. Each half takes one {d["bearing"]} bearing.'
        hardware = f'Two {d["bearing"]} bearings and a 6 mm axle. The STL contains one half. The 3MF includes two copies.'
        fit = "Place the wide flat faces together with the bearing seats facing out. Check the axle spacing and clearance against your extrusion."
        if d["bearing"] == "696":
            fit += " The inner shoulder is only 0.1 mm thick per half. Check that your slicer retains this step before printing."
        if d["outside_mm"] == 24 and d["bearing"] == "606":
            fit += " The 17 mm bearing seat intersects the taper before the nominal end face. The thin edge and exposed bearing need a fit check."
    elif d["split"]:
        rim = "A rounded groove accepts a 5 mm round-section tyre." if d["groove"] else "The plain rim has no tyre groove."
        summary = f"A split wheel with a central 606 bearing seat and mounting holes on the OOBB grid. {rim}"
        hardware = "One 606 bearing, four M3 countersunk screws and four M3 nuts. Both wheel halves share one STL."
        fit = ("Set the bearing into one half. Turn the second half over and align each countersink with a hexagonal recess "
               "on the other side. Fit the nuts and screws, then check the wheel turns freely.")
    elif d["oring_type"]:
        summary = "A solid wheel with a circumferential groove sized for a 314 O-ring. The original design has no axle hole."
        hardware = "One printed wheel and one 314 O-ring."
        fit = "Seat the ring evenly around the rim. Adapt the solid centre in CAD if you need an axle mount."
    else:
        summary = "A compact wheel with a 5 mm round-section tyre groove and a 606 bearing pocket that opens on one side."
        hardware = "One printed wheel and one 606 bearing."
        fit = "Insert the bearing through the wider opening. Check that the inner race clears the retaining lip."
    return summary, hardware, fit


def part_page(folder, part, leaf):
    d = part["oobb_details"]
    title = part["name_proper"]
    summary, hardware, fit = describe(part)
    name = part["id"]
    metadata = (folder / "working.yaml").read_text(encoding="utf-8").strip()
    lines = [f"# {title}", "", NOTICE, "", "## Summary", "", summary, "",
             f"[![{title} in profile and in print orientation](3dpr_presentation.png)](3dpr_presentation.png)",
             "", ORIGIN, "", "## Details", "", f"Full OOMP ID `{name}`", "",
             f"[Part folder](./) · [OOBB navigation]({relative(INDEX, folder)}/) · [Taxonomy leaf]({relative(leaf, folder)}/)", "",
             "| Dimension | Value |", "| --- | --- |", f'| Outside diameter | {d["outside_mm"]:g} mm |',
             f'| Nominal wheel depth | {d["depth"]:g} mm |',
             f'| Bearing | {d["bearing"] or "None"} |',
             f'| Pieces per wheel | {part["copies"] * part["bodies_per_stl"]} |']
    if d["groove"]:
        lines.append(f'| Groove section | {d["groove"]:g} mm |')
    lines += ["", "Use the [print-adjusted STL](3dpr_solidcraft.stl) for printing. "
              "The [nominal model](true.step) and [nominal views](true_presentation.png) show the design without print allowances.",
              "", "<details>", "<summary>Full OOMP metadata</summary>", "", "```yaml", metadata, "```", "", "</details>",
              "", "## Parts", "", hardware, "",
              render_part_print_summary(folder.resolve(), folder.resolve(), ROOT), "",
              "## Assembly", "", fit, "", "Physical fit has not been tested."]
    write_page(folder, lines)


def root_page(items):
    folder, part = next(((folder, p) for folder, p in items if p["oobb_details"]["outside_mm"] == 74
                         and p["oobb_details"]["groove"]), items[0])
    title = part["name_proper"]
    path = folder.as_posix()
    lines = ["# OOBB wheels", "",
             "Printable wheels for the 15 mm OOBB grid and tapered rollers for 20 × 20 mm aluminium extrusion. "
             "Choose a grooved rim for a round tyre, a plain rim for direct contact or a roller to follow an extrusion.", "",
             "Ported from [Oomlout’s v4 wheel designs](https://github.com/oomlout/oomlout_oobb_version_4/blob/41f5386997faef4473c959dfb8c929864d7bf697/oobb_get_items_oobb_wheel.py) "
             "with the original part IDs.", "", ORIGIN, "", NOTICE, "",
             f"[![{title} and its print layout]({path}/3dpr_presentation.png)]({path}/)", "",
             f"[{title}]({path}/) · [Browse all {len(items)} wheels]({INDEX.as_posix()}/)", "",
             "## Details", "",
             "The 44 mm and 74 mm wheels use a 606 bearing. The compact 25.25 mm wheel takes the same bearing from one side. "
             "The 23.75 mm O-ring wheel has a solid centre. For extrusion rollers, choose the bearing size as well as the rim diameter.", "",
             "Each folder includes editable OpenSCAD and SolidCraft files, STEP models and STLs. "
             "Run `python action_make_all.py` to rebuild the catalogue. See the [build guide](CAD_BUILDING.md) for setup and checks.", "",
             "## Parts", "",
             "The larger wheels print as matched halves. Roller STLs contain a single half, so print two copies. "
             "The printer projects include the full quantity for one wheel. Supply the bearings, fasteners and tyres separately.", "",
             "## 3D Print", "",
             "[Download the combined 3MF](output/main/working.3mf) · [Plate guide](output/main/README.md) · [Printer files](output/main/)", "",
             "The editable project uses a Bambu Lab P1S, a 0.4 mm nozzle and PLA. Select one plate per design. "
             "For other printers, use the print-adjusted STL in the part folder.", "",
             "## Assembly", "",
             "Open a wheel in the [catalogue](navigation_oobb/oobb/part/wheel/) for its hardware and fitting notes. "
             "Check the bearing fit and tyre clearance on a test print. These designs have not been physically tested here."]
    write_page(Path("."), lines)


def main(**kwargs):
    part_filter = kwargs.get("filter", "")
    items = list(records(filter=part_filter))
    for folder, part in items:
        leaf = leaf_path(part)
        leaf.mkdir(parents=True, exist_ok=True)
        (leaf / "oomp_id.txt").write_text(part["id"] + "\n", encoding="utf-8")
        mesh = folder / "3dpr_solidcraft.stl"
        shutil.copyfile(mesh, leaf / mesh.name)
        if mesh.read_bytes() != (leaf / mesh.name).read_bytes():
            raise ValueError(f"STL copy failed at {leaf}")
        with Image.open(folder / "3dpr_presentation.png") as image:
            # Keep the assembled view readable on narrow catalogue pages.
            image = image.crop((40, 105, 760, 825))
            image.thumbnail((240, 240), Image.Resampling.LANCZOS)
            image.save(folder / "thumbnail.png", optimize=True)
        part_page(folder, part, leaf)
        ref = relative(folder, leaf)
        title = part["name_proper"]
        write_page(leaf, [f"# {title}", "", f"[![{title}]({ref}/thumbnail.png)]({ref}/)", "",
                          f"[Part folder and fitting notes]({ref}/) · [Print STL]({mesh.name})", "",
                          describe(part)[1], "", f'`{part["id"]}`'])
    if part_filter:
        return

    root_page(items)
    categories = defaultdict(list)
    for folder, part in items:
        directory = leaf_path(part).parent
        while directory != NAV.parent:
            categories[directory].append((folder, part))
            directory = directory.parent
    for directory, choices in categories.items():
        lines = ["# OOBB wheel catalogue", "", f"[Project overview]({relative(ROOT, directory)}/)", ""]
        if directory in (NAV, NAV / "oobb", NAV / "oobb/part"):
            lines.append(f"[Browse wheels by size and bearing]({relative(INDEX, directory)}/)")
        else:
            lines += ["| Wheel | Design |", "| --- | --- |"]
            for folder, part in sorted(choices, key=lambda row: row[1]["oobb_details"]["outside_mm"]):
                title = part["name_proper"]
                target = relative(folder, directory)
                lines.append(f"| [![{title}]({target}/thumbnail.png)]({target}/) | "
                             f"[**{title}**]({target}/)<br>{describe(part)[0]} |")
        write_page(directory, lines)
    guide = ROOT / "output/main"
    data = yaml.safe_load((guide / "plates.yaml").read_bytes())
    page = guide / "README.md"
    page.write_text(catalogue_readme(data, folder=guide, repo_root=ROOT, existing=page.read_text(encoding="utf-8")),
                    encoding="utf-8")


if __name__ == "__main__":
    main()
