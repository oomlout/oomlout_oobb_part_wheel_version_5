<!-- oobb-presentation:start -->
# Rebuilding 24 mm extrusion roller (696)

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
