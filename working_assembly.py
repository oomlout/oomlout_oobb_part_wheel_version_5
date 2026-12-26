"""Resolve each assembly from its indexed prints and measured hardware."""
from collections import Counter
import csv
import hashlib
import json
import shutil

from PIL import Image
import numpy as np
from oomp_labels import alpha_codes
from presentation import assembly_booklet
from presentation.scripts.lib.assembly_offline import publish_offline_guide
from working_pieces import ROOT, selected
import working_printed_pieces as printed

PROJECT = "https://github.com/oomlout/oomlout_oobb_part_wheel_version_5"
STYLE = dict(border="000000", border_radius_mm=3, border_width_pt=3, component_border_width_pt=1.1,
             columns=2, rows=2, font_body_pt=9, font_code_pt=7.5, font_url_prefix_pt=6, gutter_mm=4,
             margin_mm=6, page_mm=[297, 210], quantity_pt=8, quantity_shift_mm=1, thumbnail_height_mm=11)


def inventory(folder, guide):
    items = {}
    assets = {}
    for row in json.loads((folder / "pieces.json").read_bytes()):
        role = row["role"]
        if role in guide.get("alternatives", []):
            continue
        items[role] = printed.book_part(row, PROJECT)
        assets[role] = (folder / row["folder"] / "3dpr.stl", guide.get("colours", {}).get(role, "teal"))
    for role, spec in guide["hardware"].items():
        identity = spec["id"]
        digest = hashlib.md5(identity.encode("utf8"), usedforsecurity=False).hexdigest()
        code = alpha_codes(digest)[1]
        items[role] = dict(spec, key=role, md5=digest, md5_6_alpha=code, short_url="https://oom.lt/a/"+code,
                           short_label="oom.lt/a/"+code,
                           identity_source=f"https://github.com/oomlout/{spec['repo']}/tree/main/parts/{identity}")
        assets[role] = (ROOT / "source_file/assembly" / (identity + spec.get("extension", ".glb")), spec.get("material", "steel"))
    return items, assets


def stage(folder, part, raw, items, assets):
    guide = part["guide"]
    from working_fit import fitted, verify
    verify(folder,part,assets)
    placements, notes = fitted(part), guide["notes"]
    # All physical pieces should be introduced once, including repeated hardware.
    expected = Counter({key: row["quantity"] for key, row in items.items()})
    if Counter(v[0] for v in placements.values()) != expected:
        raise ValueError(f"Incorrect physical quantities for {folder.name}")
    jobs = []
    for key, (source, color) in assets.items():
        target = raw / f"part_{key}.png"
        if "index" in items[key]:
            shutil.copyfile(source.with_suffix(".png"), target)
        else:
            jobs.append(dict(objects=[(source, color, [0, 0, 0], [0, 0, 0])], target=target, size=500))
    active = []
    steps = []

    def view(key, move, eye, detail_mm=None):
        objects = []
        for name in active:
            role, position, rotation = placements[name]
            path, color = assets[role]
            position = np.array(position) + np.array(move.get(name, [0, 0, 0]))
            objects.append((path, color, position.tolist(), rotation))
        jobs.append(dict(objects=objects, target=raw / (key + ".png"), size=820 if detail_mm else 1280,
                         eye=eye, detail_mm=detail_mm))

    eye = guide.get("eye", [1.15, -1.55, 1.15])
    for i, step in enumerate(guide["steps"], 1):
        active.extend(step["add"])
        if len(set(active)) != len(active) or set(step["move"]) - set(active):
            raise ValueError(f"Check newly fitted items at step {i}")
        new = Counter(placements[name][0] for name in step["add"])
        key = f"step_{i:02d}"
        steps.append(dict(step, key=key, loose_parts=dict(new), cumulative=list(active)))
        view(key, step["move"], step.get("eye", eye))
        if "screw" in new:
            sign=1 if step["eye"][2]>0 else -1
            steps[-1]["detail_image"]=key+"_detail"
            view(key+"_detail",step["move"],[.23,-1.2,1.1*sign],50)
    if set(placements) != set(active):
        raise ValueError(f"Unplaced items: {set(placements)-set(active)}")
    view("book_cover", {}, eye)
    view("hub", {}, [.25,-.7,1.6], 43 if part["oobb_details"]["split"] else 21)
    printed.render_jobs(jobs, root=ROOT / "build/books")
    return steps, notes, placements


def publish(folder, part):
    output = folder / "assembly"
    raw = ROOT / "build" / folder.name / "manual"
    raw.mkdir(parents=True, exist_ok=True)
    output.mkdir(exist_ok=True)
    guide = part["guide"]
    items, assets = inventory(folder, guide)
    steps, notes, placements = stage(folder, part, raw, items, assets)
    split = part["oobb_details"]["split"]
    caption = ("Two screw heads and two nuts are visible on each side. Check that every nut sits flat in its hexagonal pocket."
               if split else "Check that the bearing sits squarely on its shoulder. The inner race must turn without rubbing against the printed lip.")
    book = dict(cover_title=guide["title"], cover_subtitle=guide["subtitle"], project_name=PROJECT.split("/")[-1],
                detail_heading="Fasteners at the hub" if split else "Bearing seat", detail_caption=caption,
                project_url=PROJECT, logo_svg="source_file/assembly/oomlout-LOGO-unshaded-vector.svg",
                logo_symbol_subpaths=3, details_title="Print and assembly",
                details=[s["action"] for s in steps] + notes + ["AI-generated illustrations and instructions. Physical fit remains untested."],
                summary_title="Printed parts", hardware_title="Hardware", summary_view="book_cover",
                signature_pages=4, summary_step=True, viewer_layout="a4-landscape-four-step")
    data = dict(configuration_title=guide["title"], style=STYLE, book=book, parts=items, steps=steps,
                placements=placements, printed_keys=[k for k, v in items.items() if "index" in v],
                physical_item_count=sum(p["quantity"] for p in items.values()),
                print_layout_sha256=printed.digest(folder / "3dpr_solidcraft.stl"))
    assembly_booklet.publish(output=output, data=data, raw=raw)
    assembly_booklet.review_outputs(output=output, data=data)
    slides = []
    for number, page in enumerate(data["book_pages"], 1):
        kind = page["kind"]
        indices = []
        label = page.get("title", kind.capitalize())
        if kind == "instructions":
            first = page["group"] * 4 + 1
            indices = list(range(first, min(first + 4, len(steps) + 1)))
            label = f"Steps {first}–{indices[-1]}"
        slides.append(dict(id=f"page-{number:02d}", number=number, kind=kind, label=label, steps=indices))
    publish_offline_guide(pdf=output / "assembly_instructions.pdf", title=part["name_proper"],
                          project_url=PROJECT, slides=slides, step_count=len(steps))
    with (output / "parts.csv").open("w", newline="", encoding="utf8") as stream:
        columns = ["key", "name", "quantity", "id", "index", "md5_6_alpha", "short_url", "identity_source", "bip", "md5", "oomp"]
        writer = csv.DictWriter(stream, fieldnames=columns, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        for item in items.values():
            writer.writerow(dict(item, **item.get("links", {})))
    with Image.open(raw / "book_cover.png") as image:
        image=image.crop(image.getchannel("A").getbbox())
        image.save(output / "assembled.png")
        image.thumbnail((480, 480), Image.Resampling.LANCZOS)
        image.save(output / "thumbnail.png")
    print(f"{folder.name}: {len(steps)} steps, {len(slides)} pages", flush=True)


def main(**kwargs):
    for folder, part in selected(**kwargs):
        if part.get("assembly_required"):
            publish(folder, part)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--filter", default="")
    main(**vars(parser.parse_args()))
