# Rebuilding OOBB wheels

Run the commands from the repository root. The normal build starts from the editable wheel records and writes every public design file, printer project, label, render and catalogue page locally. It does not need an AI session or a checkout of the original wheels.

## Setup

The release was built on Windows with Python 3.12, SolidCraft 0.30.0, Blender 5.2.2 and Bambu Studio 02.09.02.65.

1. Put [OOMP v5](https://github.com/oomlout/oomlout_oomp_version_5) beside this checkout as `oomlout_oomp_version_5`, or expose it on `PYTHONPATH`. The tested revision was `276231cba29fbbbcc8dd3a45c5dc6564320be858`.
2. Run `python -m pip install -r requirements.txt`.
3. Use the project_base SolidCraft helper with its configured virtual environment and SolidCraft CLI. [solidcraft/config.json](solidcraft/config.json) holds the local defaults. On a different machine, set `OOBB_SOLIDCRAFT_ROOT` to the helper directory containing `components/project_launcher/working.py` and `OOBB_SOLIDCRAFT_PYTHON` to that environment's Python executable. The helper is an external dependency of the native build.
4. Put Blender on PATH or set `BLENDER_EXE`. For slice checks, install Bambu Studio and set `BAMBU_STUDIO_EXE` if it is outside its default directory. OpenSCAD is needed only for independent mesh exports and geometry comparisons.

## Commands

| Command | Result |
| --- | --- |
| `python action_make_all.py` | Rebuild all designs, both CAD modes, printer files, renders and documentation |
| `python action_make_all.py --slice` | Also slice every per-design and combined 3MF and record checks in each plate index |
| `python action_make_all.py --filter 696_bearing --slice` | Rebuild matching parts only, leaving the combined print project and catalogue index alone |
| `python action_make_scad_no_stl.py` | Regenerate the standalone SCAD files with Python and OOMP |
| `python action_make_scad.py` | Also export independent OpenSCAD STLs for comparison |
| `python working_3mf.py --slice` | Recreate and slice print projects from the production meshes |
| `python working_presentation.py --force` | Rerender both views for both modes |
| `python working_navigation.py` | Refresh thumbnails, README pages and navigation copies |
| `python working_validate.py --slice` | Verify the delivered meshes, render hashes, links, print counts and saved slice results |
| `python -m unittest discover -s tests` | Run the build, wheel recipe and cleanup tests |

Without the native helper, the two SCAD commands still work. Each generated SCAD file also opens directly in OpenSCAD without the Python dependencies. The production meshes use the `_solidcraft.stl` suffix. The optional SCAD comparison STLs have different names.

## Editing the catalogue

[Populate](working_oomp_populate.py) declares printable variants in order. Add a `ddict_parts.append(wheel(...))` line or put the same wheel keyword arguments under `options` in [working_manual.yaml](working_manual.yaml). Retain unique taxonomy segments. Run the unfiltered build after adding a design. Review old generated directories separately when retiring or renaming an ID.

[working_oomp.py](working_oomp.py) reads `parts_source/<id>/working.yaml` and materialises `parts/<id>/working.yaml` through OOMP. [working_scad.py](working_scad.py) defines the geometry for both SCAD and [SolidCraft](working_solidcraft.py). `true` is the nominal model. `3dpr` applies the v4 hole, seat and fastener allowances. Dimensions are millimetres except for the grid wheel diameter, which uses a 15 mm pitch and a 1 mm reduction. Extrusion roller diameters are already in millimetres.

[working.py](working.py) runs the stages in dependency order. [working_publish.py](working_publish.py) checks the native files, makes the OOMP labels, creates selectable print objects, renders production geometry and writes the catalogue. Local cache files live under `build/`. Use the main build after a geometry change. Separate documentation and printer commands assume up-to-date inputs.

## Migration reference

The [former project](https://github.com/oomlout/oomlout_oobb_part_wheel) contained a disabled sample plate. The nine active designs come from [the v4 wheel list](https://github.com/oomlout/oomlout_oobb_version_4/blob/41f5386997faef4473c959dfb8c929864d7bf697/oobb_make_sets.py#L806) and [published CAD](https://github.com/oomlout/oomlout_oobb_version_4_generated_parts/tree/654a21d735523b3a7b14c07f2363fa6f108d15d5/parts). Earlier duplicate names with repeated suffixes are excluded.

The print origin sits on the bed. Large wheels contain two complementary halves. Each roller STL contains one half oriented with the wide face down. Each roller plate contains two copies. The 314 O-ring wheel retains its solid centre. The stepped nut bridge cutters overlap by 0.01 mm to avoid coincident surfaces. The groove is cut last to keep the native cuts stable.

The thin shoulder on the 24 mm 696 roller and the taper intersecting the 606 seat on the 24 mm 606 roller deserve a physical fit check. A successful slice checks the file and toolpath generation. It cannot establish printed fit, retention or running clearance.
