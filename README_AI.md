<!-- oobb-presentation:start -->
# Rebuilding OOBB wheels

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

Edit the [source definition](config/part_details) and run `python action_make_all.py --slice` from the checkout root. Filters match ID substrings. A filtered run leaves combined printer projects and the cover alone.

The populate stage preserves catalogue plate numbers. The OOMP stage expands each ID. The shared recipe supplies both SolidCraft and OpenSCAD. Print the SolidCraft STL. Grooved 13 to 15 unit rims use finer tessellation from the native STEP.

Run `python action_generate_readmes.py` for documentation edits. Use `python working_validate.py --slice --scad --browser` to check the complete release.

[Build guide](CAD_BUILDING.md) · [Published files](README.md)

## Bearing assemblies

[OOMP hardware sources](source_file/assembly/provenance.json) supply the bearing and fastener envelopes. Print stations identify the halves. Identical roller copies keep separate numbers. Assembly renders and the printer plate use the same print-oriented solids. The standalone child SCAD embeds the native facets.

Clearance checks cover the modelled shapes. Thread fit, running clearance, tyre retention and strength need a physical trial.
<!-- oobb-presentation:end -->
