<!-- oobb-presentation:start -->
# Rebuilding OOBB wheels

<!-- workshop:start -->
## Recreate the featured design

[Design](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/README.md) · [Part notes](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/README_AI.md) · [Edit inputs](config/part_details/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/working.yaml) · [Resolved record](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/working.yaml) · [Populated record](parts_source/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/working.yaml)

Full ID `oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth`

Input | Value
---|---
`oobb_details.oobb_name` | `wheel`
`oobb_details.diameter` | `3`
`oobb_details.outside_mm` | `44`
`oobb_details.depth` | `6`
`oobb_details.bearing` | ``
`oobb_details.extra` | `plain`
`oobb_details.oring_type` | ``
`oobb_details.pitch` | `15`
`oobb_details.groove` | `0`
`oobb_details.split` | `False`
`oobb_details.roller` | `False`
`oobb_details.centred` | `True`
`oobb_details.grid_limit_mm` | `19.75`
`name_proper` | `3 unit smooth wheel (44 mm)`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Measure the rim diameter and axle bore on the exported mesh. Check the bearing lip or groove where present. Use the native STL for production. Check hub width and allow room for each nut. A smooth rim and an O-ring groove use different tyre arrangements.

[Layout SCAD](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/3dpr.scad) · [Native print mesh](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/3dpr_solidcraft.stl) · [Printer project](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/working.3mf) · [Plate assignments](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/plates.yaml)

## Rebuild the documentation

Edit the full-ID YAML in `config/part_details/` and preserve its taxonomy.

Edit [working_ai.yaml](working_ai.yaml) for descriptions, links and individual design notes. The [templates](showcase/templates/) control the layout. Install the documentation dependencies with `python -m pip install -r showcase/requirements.txt`.

Each design has its own `parts/<full-id>/README_AI.md`. Run `python working_showcase.py` to refresh the workshop sections and `python working_showcase.py --check` to detect drift. Run `python working_showcase.py --render` to rebuild the [Blender scene](showcase/workshop.blend).
<!-- workshop:end -->

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

Edit the [source definition](config/part_details) and run `python action_make_all.py --slice` from the checkout root. Filters match ID substrings. A filtered run leaves combined printer projects and the cover alone.

The populate stage preserves catalogue plate numbers. The OOMP stage expands each ID. The shared recipe supplies both SolidCraft and OpenSCAD. Print the SolidCraft STL. Grooved 13 to 15 unit rims use finer tessellation from the native STEP.

Run `python action_generate_readmes.py` for documentation edits. Use `python working_validate.py --slice --scad --browser` to check the complete release.

[Build guide](CAD_BUILDING.md) · [Published files](README.md)

## Bearing assemblies

[OOMP hardware sources](source_file/assembly/provenance.json) supply the bearing and fastener envelopes. Print stations identify the halves. Identical roller copies keep separate numbers. Assembly renders and the printer plate use the same print-oriented solids. The standalone child SCAD embeds the native facets.

Clearance checks cover the modelled shapes. Thread fit, running clearance, tyre retention and strength need a physical trial.
<!-- oobb-presentation:end -->
