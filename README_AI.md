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

Run this OpenSCAD comparison from the repository root with Python 3.12 and OpenSCAD on PATH. It writes to `build/recreate/`. Print from the verified SolidCraft mesh linked below.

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

### Native CAD and print project

After editing the full-ID definition, rebuild the native models and slice the print project from the repository root.

```powershell
python action_make_all.py --filter oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth --slice
```

The wheel filter matches substrings. An ID ending in `606_bearing` can also match its smooth companion. Use `true.step` for nominal geometry and `3dpr_solidcraft.stl` for printing.

Run this check with PyYAML installed to confirm the saved print project matches the recorded mesh and inspect the final export.

```python
from hashlib import sha256
import json
from pathlib import Path
import yaml

folder = Path("parts") / "oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth"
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

**Check the result** — Compare the print orientation and number of bodies with the plate assignment. Check the rim or taper in the assembled orientation. Allow at least 22 mm from the axle centre to the running surface. Leave clearance for the wheel to turn beside the frame.

[Standard 3MF](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/working.3mf) · [Layout SCAD](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/3dpr.scad) · [Native print mesh](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/3dpr_solidcraft.stl) · [Plate assignments](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/plates.yaml) · [Nominal STEP](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/true.step) · [SolidCraft print model](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/3dpr.solidcraft) · [Print measurements](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/3dpr_solidcraft_measurements.json) · [Nominal measurements](parts/oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth/true_solidcraft_measurements.json)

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
