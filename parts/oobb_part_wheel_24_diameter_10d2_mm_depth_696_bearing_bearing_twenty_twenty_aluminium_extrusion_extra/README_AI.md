<!-- oobb-presentation:start -->
# Rebuilding 24 mm extrusion roller (696)

<!-- workshop:start -->
## Recreate this design

[Design](README.md) · [Edit inputs](../../config/part_details/oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra/working.yaml) · [Resolved record](working.yaml) · [Populated record](../../parts_source/oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra/working.yaml) · [Project workflow](../../README_AI.md)

Full ID `oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra`

Input | Value
---|---
`oobb_details.oobb_name` | `wheel`
`oobb_details.diameter` | `24`
`oobb_details.outside_mm` | `24`
`oobb_details.depth` | `10.2`
`oobb_details.bearing` | `696`
`oobb_details.extra` | `bearing_twenty_twenty_aluminium_extrusion`
`oobb_details.oring_type` | ``
`oobb_details.pitch` | `15`
`oobb_details.groove` | `0`
`oobb_details.split` | `False`
`oobb_details.roller` | `True`
`name_proper` | `24 mm extrusion roller (696)`
`bodies_per_stl` | `1`
`copies` | `2`

Run from the repository root with Python 3.12 and OpenSCAD on PATH. The output goes to `build/recreate/` under this ID. This exports the committed geometry. Use the source workflow below after changing parameters.

```python
from pathlib import Path
import subprocess
import shutil

part = Path("parts") / "oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra"
output = Path("build") / "recreate" / part.name
output.mkdir(parents=True, exist_ok=True)
cad = shutil.which("openscad")
if not cad:
    raise FileNotFoundError("OpenSCAD")
files = ['3dpr.scad', 'part_1/3dpr.scad', 'part_2/3dpr.scad']
for name in files:
    dst = output / Path(name).with_suffix(".stl")
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([cad, "-o", str(dst), str(part / name)], check=True)
    assert dst.stat().st_size > 84, dst
```

To rebuild from the editable definition, run `python action_make_all.py --filter oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra` from the repository root. This updates published files and can also refresh shared indexes.

**Check the result** — Measure the rim diameter and axle bore on the exported mesh. Check the bearing lip or groove where present. Use the native STL for production.

[Layout SCAD](3dpr.scad) · [Native print mesh](3dpr_solidcraft.stl) · [Printer project](working.3mf) · [Plate assignments](plates.yaml) · [Assembly PDF](assembly/assembly_instructions.pdf) · [First of 2 indexed pieces](part_1/)
<!-- workshop:end -->

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

Edit the [source definition](../../config/part_details/oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra/working.yaml) and run `python action_make_all.py --slice --filter oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra` from the checkout root. Filters match ID substrings. A filtered run leaves combined printer projects and the cover alone.

The populate stage preserves catalogue plate numbers. The OOMP stage expands each ID. The shared recipe supplies both SolidCraft and OpenSCAD. Print the SolidCraft STL. Grooved 13 to 15 unit rims use finer tessellation from the native STEP.

Run `python action_generate_readmes.py` for documentation edits. Use `python working_validate.py --slice --scad --browser` to check the complete release.

[Build guide](../../CAD_BUILDING.md) · [Published files](README.md)

## Bearing assemblies

[OOMP hardware sources](../../source_file/assembly/provenance.json) supply the bearing and fastener envelopes. Print stations identify the halves. Identical roller copies keep separate numbers. Assembly renders and the printer plate use the same print-oriented solids. The standalone child SCAD embeds the native facets.

Clearance checks cover the modelled shapes. Thread fit, running clearance, tyre retention and strength need a physical trial.

- Use bearing_shoulder.3mf with its 0.1 mm first layer. The standard 0.2 mm slice misses both shoulders. Check both printed lips.
- Print one plate in teal PLA using the supplied orientation. Clear loose strands from the bearing seat.
- Fit is based on CAD. Check clearances on a trial print. Never force a bearing into a tight seat.
- 696 bearing. Inside diameter 6 mm, outside diameter 15 mm, width 5 mm. The mounting axle is separate.
- The axle and retention hardware depend on your frame. Keep the wide faces together during mounting.

[Measurements](fit_checks.json)
<!-- oobb-presentation:end -->
