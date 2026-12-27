"""Public wheel downloads, step-by-step guides and paired maintenance notes."""
import json
from pathlib import Path

from working_navigation import ROOT, ORIGIN, relative, write_page

SITE = "https://oomlout.github.io/oomlout_oobb_part_wheel_version_5/"


def viewer(folder):
    return SITE + "parts/" + folder.name + "/assembly/assembly_instructions.html"


def guide_links(folder, base):
    target = relative(folder / "assembly", base)
    download = f"https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/raw/refs/heads/main/parts/{folder.name}/assembly/assembly_instructions.html"
    return (f"[Interactive guide]({viewer(folder)}) · [Full assembly guide (PDF)]({target}/assembly_instructions.pdf) · "
            f"[Download offline HTML]({download}) · [Parts CSV]({target}/parts.csv)")


def design_links(folder, part, base=None):
    base = base or folder
    links = []
    special = bool(part.get("fit", {}).get("first_layer_mm"))
    warning = ""
    if special:
        warning = f"**[Print with 0.1 mm first layer]({relative(folder/'bearing_shoulder.3mf', base)})**"
        if (folder/"shoulder_check.json").is_file():
            warning += f" · [Toolpath comparison]({relative(folder/'shoulder_check.json',base)})"
        warning += "\n\nThe 0.2 mm standard slice omits both bearing shoulders. Use the project above.\n\n"
    if part.get("assembly_required"):
        links.append(guide_links(folder, base))
    for title, filename in (("Print project", "working.3mf"), ("STL", "3dpr_solidcraft.stl"),
                            ("STEP", "3dpr.step"), ("SolidCraft", "3dpr.solidcraft"),
                            ("OpenSCAD", "3dpr.scad"), ("Build notes", "README_AI.md")):
        label = "Standard project for comparison" if special and filename=="working.3mf" else title
        links.append(f"[{label}]({relative(folder/filename, base)})")
    return warning + " · ".join(links)


def guide_section(folder, part):
    book = json.loads((folder / "assembly/assembly_manifest.json").read_bytes())
    items = book["parts"]
    lines = ["### Individual prints", "", "| Preview | Piece | Plate | Code | Files |", "| --- | --- | --- | --- | --- |"]
    for key in book["printed_keys"]:
        item = items[key]
        path = f"part_{item['index']}"
        name = item["name"]
        lines.append(f'| [<img src="{path}/3dpr.png" alt="{name}" width="104">]({path}/) | [{name}]({path}/) | 1 | '
                     f'[{item["md5_6_alpha"]}]({item["short_url"]}) | [STL]({path}/3dpr.stl) · '
                     f'[SCAD]({path}/3dpr.scad) · [PNG]({path}/3dpr.png) |')
    lines += ["", "### Purchased hardware", ""]
    for item in book["summary_inventory"]["hardware"]:
        lines.append(f'- {item["quantity"]} × [{item["name"]}]({item["identity_source"]})')
    lines += ["", "Use the part names for direct links if a short code is unavailable.",
              "", "## Assembly", "", guide_links(folder, folder), "",
              '[<img src="assembly/assembled.png" width="480" alt="Assembled wheel">](assembly/assembled.png)', ""]
    for note in part["guide"]["notes"]:
        lines.append("- " + note)
    for i, step in enumerate(book["steps"],1):
        lines += ["", f"### {i}. {step['title']}", "", step["action"], ""]
        for key, count in step["loose_parts"].items():
            item = items[key]
            url = f"part_{item['index']}/" if "index" in item else item["identity_source"]
            lines.append(f'- {count} × [{item["name"]}]({url}) ([{item["md5_6_alpha"]}]({item["short_url"]}))')
        path = f"assembly/cards/step_{i:02d}.png"
        lines += ["", f'[<img src="{path}" width="500" alt="{step["title"]}">]({path})']
    lines += ["", "Physical fit has not been tested. [CAD clearance report](fit_checks.json) · "
              "[Assembly record](assembly/assembly_manifest.json) · [Printed piece codes](pieces.json)"]
    return lines


def guide_index(items):
    kits = [(folder, part) for folder, part in items if part.get("assembly_required")]
    example = next(folder for folder,part in kits if part["oobb_details"]["split"] and part["oobb_details"]["groove"])
    lines = ["The split wheels use one 606 bearing and two pairs of opposing M3 fasteners. "
             "Each tapered roller uses two matching prints and two bearings. A mounting axle is separate.", "",
             "**Check the 24 mm rollers before printing.** The 696 design has a 0.1 mm shoulder per half. "
             "On the 606 design the bearing extends about 0.65 mm beyond the taper. Trial-fit both designs.", "",
             "| Wheel | Bearing | Assembly and downloads |", "| --- | --- | --- |"]
    for folder, part in kits:
        path = folder.as_posix()
        title = part["name_proper"]
        thumb = f'[<img src="{path}/assembly/thumbnail.png" alt="{title}" width="126">]({path}/)'
        hardware = part["guide"]["hardware"]["bearing"]
        lines.append(f'| {thumb}<br>[{title}]({path}/) | {hardware["quantity"]} × {part["oobb_details"]["bearing"]} | '
                     f'{guide_links(folder,ROOT)} |')
    banner = ("Choose a smooth wheel, an O-ring rim, a split bearing wheel or a roller for 20 × 20 mm extrusion. "
              "[Compare wheels](#bearing-free-wheels) · [All bearing guides](#assembly) · [Maintenance](README_AI.md)\n\n"
              + "**44 mm split wheel** · " + guide_links(example, ROOT))
    return banner, lines


def maintenance(folder, part=None):
    path = ROOT/"config/part_details"
    command = "python action_make_all.py --slice"
    title = "OOBB wheels"
    if part:
        path = path / part["id"] / "working.yaml"
        command += " --filter " + part["id"]
        title = part["name_proper"]
    lines = [f"# Rebuilding {title}", "", ORIGIN, "",
             f"Edit the [source definition]({relative(path,folder)}) and run `{command}` from the checkout root. "
             "Filters match ID substrings. A filtered run leaves combined printer projects and the cover alone.", "",
             "The populate stage preserves catalogue plate numbers. The OOMP stage expands each ID. "
             "The shared recipe supplies both SolidCraft and OpenSCAD. Print the SolidCraft STL. "
             "Grooved 13 to 15 unit rims use finer tessellation from the native STEP.", "",
             "Run `python action_generate_readmes.py` for documentation edits. "
             "Use `python working_validate.py --slice --scad --browser` to check the complete release.", "",
             f"[Build guide]({relative(ROOT/'CAD_BUILDING.md',folder)}) · [Published files](README.md)"]
    if not part or part.get("assembly_required"):
        lines += ["", "## Bearing assemblies", "",
                  f"[OOMP hardware sources]({relative(ROOT/'source_file/assembly/provenance.json',folder)}) supply the bearing and fastener envelopes. "
                  "Print stations identify the halves. Identical roller copies keep separate numbers. "
                  "Assembly renders and the printer plate use the same print-oriented solids. The standalone child SCAD embeds the native facets.", "",
                  "Clearance checks cover the modelled shapes. Thread fit, running clearance, tyre retention and strength need a physical trial."]
    if part and part.get("assembly_required"):
        lines += ["", *["- " + note for note in part["guide"]["notes"]], "", "[Measurements](fit_checks.json)"]
    write_page(folder, lines, name="README_AI.md")
