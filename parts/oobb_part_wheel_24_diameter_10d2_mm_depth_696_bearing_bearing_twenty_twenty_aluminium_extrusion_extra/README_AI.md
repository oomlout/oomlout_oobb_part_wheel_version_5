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

Run this OpenSCAD comparison from the repository root with Python 3.12 and OpenSCAD on PATH. It writes to `build/recreate/`. Print from the verified SolidCraft mesh linked below.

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

### Native CAD and print project

After editing the full-ID definition, rebuild the native models and slice the print project from the repository root.

```powershell
python action_make_all.py --filter oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra --slice
```

The wheel filter matches substrings. An ID ending in `606_bearing` can also match its smooth companion. Use `true.step` for nominal geometry and `3dpr_solidcraft.stl` for printing.

Run this check with PyYAML installed to confirm the saved print project matches the recorded mesh and inspect the final export.

```python
from hashlib import sha256
import json
from pathlib import Path
import yaml

folder = Path("parts") / "oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra"
job = yaml.safe_load((folder / "plates.yaml").read_bytes())["files"][0]
plate = job["plates"][0]
assert plate["part_id"] == folder.name
assert sha256((folder / job["file"]).read_bytes()).hexdigest() == job["sha256"]
for file, digest in zip(plate["source_stls"], plate["source_sha256"], strict=True):
    assert sha256(Path(file).read_bytes()).hexdigest() == digest
report = json.loads((folder / "3dpr_solidcraft_measurements.json").read_bytes())
mesh = report["stl_export"]["final_mesh"]
assert mesh["watertight"] and mesh["positive_volume"]
print(mesh["bounds_mm"], mesh["solid_count"])
comparison = folder / "shoulder_check.json"
if comparison.exists():
    recommended = json.loads(comparison.read_bytes())["recommended"]
    assert sha256((folder / recommended["file"]).read_bytes()).hexdigest() == recommended["sha256"]
    print("Use", recommended["file"])
```

**Check the result** — Compare the print orientation and number of bodies with the plate assignment. Check the rim or taper in the assembled orientation. Print bearing_shoulder.3mf. Its 0.1 mm first layer retains both shoulders. The standard 0.2 mm slice loses them. Inspect both inner lips before fitting the bearings.

[Print with 0.1 mm first layer](bearing_shoulder.3mf) · [Compare shoulder slices](shoulder_check.json) · [Standard 3MF](working.3mf) · [Layout SCAD](3dpr.scad) · [Native print mesh](3dpr_solidcraft.stl) · [Plate assignments](plates.yaml) · [Assembly PDF](assembly/assembly_instructions.pdf) · [Nominal STEP](true.step) · [SolidCraft print model](3dpr.solidcraft) · [Print measurements](3dpr_solidcraft_measurements.json) · [Nominal measurements](true_solidcraft_measurements.json) · [First of 2 indexed pieces](part_1/)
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
