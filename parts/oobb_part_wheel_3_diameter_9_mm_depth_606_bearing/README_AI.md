<!-- oobb-presentation:start -->
# Rebuilding 44 mm grooved wheel

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

Edit the [source definition](../../config/part_details/oobb_part_wheel_3_diameter_9_mm_depth_606_bearing/working.yaml) and run `python action_make_all.py --slice --filter oobb_part_wheel_3_diameter_9_mm_depth_606_bearing` from the checkout root. Filters match ID substrings. A filtered run leaves combined printer projects and the cover alone.

The populate stage preserves catalogue plate numbers. The OOMP stage expands each ID. The shared recipe supplies both SolidCraft and OpenSCAD. Print the SolidCraft STL. Grooved 13 to 15 unit rims use finer tessellation from the native STEP.

Run `python action_generate_readmes.py` for documentation edits. Use `python working_validate.py --slice --scad --browser` to check the complete release.

[Build guide](../../CAD_BUILDING.md) · [Published files](README.md)

## Bearing assemblies

[OOMP hardware sources](../../source_file/assembly/provenance.json) supply the bearing and fastener envelopes. Print stations identify the halves. Identical roller copies keep separate numbers. Assembly renders and the printer plate use the same print-oriented solids. The standalone child SCAD embeds the native facets.

Clearance checks cover the modelled shapes. Thread fit, running clearance, tyre retention and strength need a physical trial.

- Print one plate in teal PLA using the supplied orientation. Clear loose strands from the bearing seat.
- Fit is based on CAD. Check clearances on a trial print. Never force a bearing into a tight seat.
- 606 bearing. Inside diameter 6 mm, outside diameter 17 mm, width 6 mm. The mounting axle is separate.
- The proposed M3 x 10 mm screws leave about 1.5 mm of exposed tip on each side. Allow space for these tips.
- The optional 5 mm round tyre is separate. Measured groove root diameter 39 mm. Check retention before use.

[Measurements](fit_checks.json)
<!-- oobb-presentation:end -->
