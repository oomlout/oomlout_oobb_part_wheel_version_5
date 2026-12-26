"""Build compact wheel READMEs and the taxonomy browser from the active records."""
from collections import defaultdict
import os
from pathlib import Path
import re
import shutil

from PIL import Image
import yaml

from working_oomp import records
from working_scad import centred_grid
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


def write_page(folder, lines, name="README.md"):
    page = folder / name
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
        hardware = f'Two {d["bearing"]} bearings. Supply a 6 mm axle for your frame. The STL contains one half. The 3MF includes two copies.'
        if d["bearing"] == "696":
            hardware += " Use bearing_shoulder.3mf. The standard first layer omits both retaining lips."
        fit = "Place the wide flat faces together with the bearing seats facing out. Check the axle spacing and clearance against your extrusion."
        if d["bearing"] == "696":
            fit += " Use bearing_shoulder.3mf. Its 0.1 mm first layer preserves the inner shoulder in each half."
        if d["outside_mm"] == 24 and d["bearing"] == "606":
            fit += " The 17 mm bearing seat intersects the taper before the nominal end face. The thin edge and exposed bearing need a fit check."
    elif d["split"]:
        rim = "The rim has a groove for an optional 5 mm round-section tyre." if d["groove"] else "The plain rim has no tyre groove."
        summary = f"A split wheel with a central 606 bearing seat and mounting holes on the OOBB grid. {rim}"
        hardware = "One 606 bearing, four M3 × 10 mm countersunk screws and four M3 hex nuts. Allow about 1.5 mm of screw tip clearance on each face."
        fit = ("Set the bearing into one half. Turn the second half over and align each countersink with a hexagonal recess "
               "on the other side. Fit the nuts and screws, then check the wheel turns freely.")
    elif d.get("centred"):
        summary = "A one-piece wheel with a centred M6 axle hole and no bearings. "
        hardware = "One printed wheel and an M6 axle."
        fit = "Print flat and check the axle clearance."
        if d["groove"]:
            ring = f'AS568-{d["oring_type"]}'
            summary += f"The grooved rim takes an {ring} O-ring."
            hardware += f' Choose an {ring} ring with a {d["ring_id_mm"]:.2f} mm inside diameter and a {d["groove"]:.2f} mm section.'
            fit += " Roll the O-ring into the groove without twisting it. Check retention and tyre clearance as the wheel turns."
        else:
            summary += "The smooth rim runs directly on its printed surface."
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
    if d.get("centred"):
        sizes = [size for x, y, size in centred_grid(**d)]
        lines += [f'| M6 holes, including axle | {sizes.count("m6")} |',
                  f'| M3 holes | {sizes.count("m3")} |',
                  f'| Grid pitch / half pitch | {d["pitch"]:g} / {d["pitch"]/2:g} mm |']
        if d["groove"]:
            lines += [f'| O-ring | AS568-{d["oring_type"]} |',
                      f'| Free inside diameter | {d["ring_id_mm"]:.2f} mm |',
                      f'| Groove root diameter | {d["groove_root_mm"]:.2f} mm |',
                      f'| Calculated ID stretch | {d["stretch_percent"]:.2f}% |']
        lines += ["", f'[Both rims and O-ring sizes]({relative(ROOT, folder)}/#bearing-free-wheels)']
    lines += ["", "Use the [print-adjusted STL](3dpr_solidcraft.stl) for printing. "
              "The [nominal model](true.step) and [nominal views](true_presentation.png) show the design without print allowances.",
              "", "<details>", "<summary>Full OOMP metadata</summary>", "", "```yaml", metadata, "```", "", "</details>",
              "", "## Parts", "", hardware, "",
              render_part_print_summary(folder.resolve(), folder.resolve(), ROOT), "",
              "## Assembly", "", fit, "", "Physical fit has not been tested."]
    from working_documentation import design_links, guide_section, maintenance
    links = design_links(folder, part)
    lines[2:2] = [links, ""]
    if part.get("assembly_required"):
        lines[lines.index("## Assembly"):] = guide_section(folder, part)
    write_page(folder, lines)
    maintenance(folder, part)


def root_page(items):
    guide = yaml.safe_load(Path("output/main/plates.yaml").read_bytes())
    pairs = defaultdict(dict)
    for folder, part in items:
        d = part["oobb_details"]
        if d.get("centred"):
            pairs[d["diameter"]][bool(d["groove"])] = (folder.as_posix(), d)
    examples = []
    for folder, part in items:
        d = part["oobb_details"]
        if (d["oring_type"] == "314" or (d["split"] and d["diameter"] == 5 and d["groove"])
                or (d["roller"] and d["outside_mm"] == 29)):
            path = folder.as_posix()
            examples.append(f'[![{part["name_proper"]}]({path}/thumbnail.png)]({path}/)')
    from working_documentation import guide_index, maintenance
    banner, guides = guide_index(items)
    lines = ["# OOBB wheels", "", banner, "",
             "[![Turquoise OOBB wheels with smooth rims, O-ring tyres and a split bearing wheel](presentation/wheels.png)](presentation/wheels.png)", "",
             f"[Browse all {len(items)} designs]({INDEX.as_posix()}/) · [Print guide](output/main/README.md) · "
             "[Editable Blender scene](presentation/wheels.blend) · [Build guide](CAD_BUILDING.md)", "",
             "## Bearing-free wheels", "",
             "Choose a **smooth** rim for direct contact or a **grooved** rim for a rubber tyre. "
             "Both versions are 6 mm thick and share the same mounting holes. "
             "The M6 grid starts at the axle and repeats every 15 mm, with M3 holes at the intermediate 7.5 mm positions. "
             "Even sizes keep the grid centred. The smallest wheel has one M6 hole surrounded by eight M3 holes.", "",
             "Open either rim for its STL, STEP, OpenSCAD and individual printer project. All dimensions below are in millimetres.", "",
             "| Units | Rim Ø | Smooth | Grooved | O-ring | Free ID | Groove root Ø | ID stretch |",
             "| ---: | ---: | --- | --- | --- | ---: | ---: | ---: |"]
    for size, rims in sorted(pairs.items()):
        smooth, _ = rims[False]
        grooved, d = rims[True]
        lines.append(f'| **{size}** | {d["outside_mm"]} | [Smooth]({smooth}/) | [Grooved]({grooved}/) | '
                     f'AS568-{d["oring_type"]} | {d["ring_id_mm"]:.2f} | {d["groove_root_mm"]:.2f} | {d["stretch_percent"]:.2f}% |')
    lines += ["", "### Choosing a tyre", "",
              "The new wheels use the same **5.33 mm** round section as the original AS568-314. "
              "Match the dash number and the unstretched inside diameter (ID) in the table. "
              "The rim diameter excludes the tyre. Ring dimensions come from the "
              "[Parker O-Ring Guide, 2-3xx series](https://www.parker.com/content/dam/Parker-com/Literature/Praedifa/Catalogs/Catalog_O-Ring-Guide_PTD5712-EN.pdf#page=45).", "",
              "ID stretch is `100 × (groove root diameter / free ID − 1)`. "
              "The selections use the [Parker O-Ring Handbook](https://www.parker.com/content/dam/Parker-com/Literature/O-Ring-Division-Literature/ORD-5700.pdf#page=53) "
              "5% seal stretch guideline as a starting point for tyres. Check retention and rolling clearance on a test print. "
              "These fits have not been physically tested.", "",
              "## Bearing wheels, rollers and the original 314", "",
              "The [full catalogue](" + INDEX.as_posix() + "/) also includes the nine "
              "[v4 designs](https://github.com/oomlout/oomlout_oobb_version_4/blob/41f5386997faef4473c959dfb8c929864d7bf697/oobb_get_items_oobb_wheel.py) with their original IDs. "
              "The 23.75 mm wheel retains its solid centre and original 314 groove. "
              "The compact 25.25 mm wheel accepts a 606 bearing from one side. "
              "The 44 and 74 mm bearing wheels print in matched halves. The tapered rollers for 20 × 20 mm extrusion need two copies of the same half.", "",
              " ".join(examples), "", "## 3D Print", "",
              "The [plate guide](output/main/README.md) lists one plate per design, including all printed pieces. "
              "The editable projects use a Bambu Lab P1S, a 0.4 mm nozzle and PLA. For other printers, use the print-adjusted STL in each part folder.", ""]
    for folder, part in items:
        if part.get("fit", {}).get("first_layer_mm"):
            lines += [f"**For the 696 roller, use [the 0.1 mm first-layer project]({folder.as_posix()}/bearing_shoulder.3mf).** "
                      "The standard slice of plate 7 omits the two bearing shoulders.", ""]
    links = []
    for volume in guide["files"]:
        plates = volume["plates"]
        first = plates[0]["catalogue_plate"]
        last = plates[-1]["catalogue_plate"]
        label = f"Plates {first}–{last}" if first != last else f"Plate {first}"
        links.append(f'[{label}](output/main/{volume["file"]})')
    lines += [" · ".join(links), "", "## Rebuild", "",
              "Run `python action_make_all.py` to regenerate the CAD, print projects, Blender scene and documentation. "
              "The [build guide](CAD_BUILDING.md) covers setup, editing and verification.", "", NOTICE, "", ORIGIN]
    lines += ["", "## Assembly", "", *guides]
    write_page(Path("."), lines)
    maintenance(Path("."))


def main(**kwargs):
    part_filter = kwargs.get("filter", "")
    items = list(records(filter=part_filter))
    from working_documentation import design_links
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
                          design_links(folder,part,leaf), "",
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
