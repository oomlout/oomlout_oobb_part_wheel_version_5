# Rebuilding OOBB wheels

Run the commands from the repository root. The normal build starts from the editable wheel records and writes every public design file, printer project, label, render and catalogue page locally. It does not need an AI session or a checkout of the original wheels.

## Setup

The release was built on Windows with Python 3.12, SolidCraft 0.30.0, Blender 5.2.2 and Bambu Studio 02.09.02.65.

1. Put [OOMP v5](https://github.com/oomlout/oomlout_oomp_version_5) beside this checkout as `oomlout_oomp_version_5`, or expose it on `PYTHONPATH`. The tested revision was `276231cba29fbbbcc8dd3a45c5dc6564320be858`.
2. Run `python -m pip install -r requirements.txt`. For offline viewer checks run `python -m playwright install chromium`.
3. Use the project_base SolidCraft helper with its configured virtual environment and SolidCraft CLI. [solidcraft/config.json](solidcraft/config.json) holds the local defaults. On a different machine, set `OOBB_SOLIDCRAFT_ROOT` to the helper directory containing `components/project_launcher/working.py` and `OOBB_SOLIDCRAFT_PYTHON` to that environment's Python executable. The helper is an external dependency of the native build.
4. Put Blender on PATH or set `BLENDER_EXE`. For slice checks, install Bambu Studio and set `BAMBU_STUDIO_EXE` if it is outside its default directory. OpenSCAD is needed only for independent mesh exports and geometry comparisons.

## Commands

For a documentation or assembly refresh with unchanged geometry, retain the existing native files. The published native manifests describe the CAD inputs at export time. The updated wheel metadata adds piece roles, guide text and longer labels. It leaves the dimensional recipe unchanged. Run the following stages from the checkout root.

```powershell
python working_oomp_populate.py
python working_oomp.py
python working_svg.py
python working_pieces.py
python working_3mf.py --slice
python working_assembly.py
python action_generate_readmes.py
python working_validate.py --slice --scad --browser
```

Use the full build after changing geometry.

| Command | Result |
| --- | --- |
| `python action_make_all.py` | Rebuild all designs, both CAD modes, printer files, renders and documentation |
| `python action_make_all.py --slice` | Also slice every per-design and combined 3MF and record checks in each plate index |
| `python action_make_all.py --filter 696_bearing --slice` | Rebuild matching parts only, leaving the combined print project and catalogue index alone |
| `python action_make_all.py --filter plain_m6 --slice` | Rebuild both rims of all bearing-free M6 wheels |
| `python action_make_scad_no_stl.py` | Regenerate the standalone SCAD files with Python and OOMP |
| `python action_make_scad.py` | Also export independent OpenSCAD STLs for comparison |
| `python working_3mf.py --slice` | Recreate and slice print projects from the production meshes |
| `python working_presentation.py --force` | Rerender both views for both modes |
| `python working_hero.py --preview` | Render a quick cover under `build/hero/` |
| `python working_hero.py --force` | Rebuild the editable scene and 2400 × 1344 cover from the print-adjusted STLs |
| `python working_navigation.py` | Refresh thumbnails, README pages and navigation copies |
| `python action_generate_readmes.py` | Regenerate documentation from the current print and guide files |
| `python working_pieces.py` | Export the individual wheel bodies and half wheels for bearing builds |
| `python working_assembly.py` | Check CAD fit, render cumulative steps, publish booklets and interactive guides |
| `python working_validate.py --slice --scad --browser` | Check all wheel files and printer records, rebuild isolated child SCADs and test offline viewers at desktop and phone widths |
| `python working_validate.py --slice` | Verify the delivered meshes, render hashes, links, print counts and saved slice results |
| `python -m unittest discover -s tests` | Run the build, wheel recipe and cleanup tests |

Without the native helper, the two SCAD commands still work. Each generated SCAD file also opens directly in OpenSCAD without the Python dependencies. The production meshes use the `_solidcraft.stl` suffix. The optional SCAD comparison STLs have different names.

## Editing the catalogue

[Populate](working_oomp_populate.py) reads one [full-ID declaration](config/part_details/) per design. Assign the next catalogue plate number when adding a design. Keep existing plate numbers and print indexes stable. The optional [manual file](working_manual.yaml) remains available for older local examples. Run the unfiltered build after adding a design. Review old generated directories separately when retiring or renaming an ID.

[working_oomp.py](working_oomp.py) reads `parts_source/<id>/working.yaml` and materialises `parts/<id>/working.yaml` through OOMP. [working_scad.py](working_scad.py) defines the geometry for both SCAD and [SolidCraft](working_solidcraft.py). `true` is the nominal model. `3dpr` applies the v4 hole, seat and fastener allowances. Dimensions are millimetres except for the grid wheel diameter, which uses a 15 mm pitch and a 1 mm reduction. Extrusion roller diameters are already in millimetres.

[working.py](working.py) runs the stages in dependency order. [working_publish.py](working_publish.py) checks the native files, makes the OOMP labels, creates selectable print objects, renders production geometry and writes the catalogue. Local cache files live under `build/`. Use the main build after a geometry change. Separate documentation and printer commands assume up-to-date inputs.

## Bearing-free wheel sizes

Each grooved wheel definition records the diameter in grid units, AS568 dash number, free inside diameter, groove root and calculated stretch. Its smooth companion shares the grid limit. Both use a 6 mm body and a rim diameter of `15 × units − 1` mm. See the [size table and sources](README.md#bearing-free-wheels) before adding another pair.

The 5.33 mm circular cutter sits at mid-depth. Its innermost diameter is the groove root. The default root is 3.33 mm smaller than the rim. Sizes 2, 3, 4 and 6 override it for ring stretch and grid clearance. The smooth version keeps the same hole boundary. The grid starts at the axle and leaves at least 1 mm of material between a print-adjusted hole and the groove. The nominal M6 and M3 diameters are 6 and 3 mm. Print diameters are 6.5 and 3.6 mm.

On grooved wheels of 13 units and above, the default native STL tessellation leaves coarse facets in the tyre seat. [working_mesh.py](working_mesh.py) uses Open CASCADE through `cadquery-ocp` to triangulate the analytic SolidCraft STEP with 0.025 mm linear and 0.22 radian angular deflection settings. The export manifest records the STEP checksum and meshing settings. The measurements file preserves the original and final mesh statistics.

The validation stage takes a section through each exported wheel, measures the groove and both hole sizes, and checks every position and the total through-hole count. The 224 mm wheel prints at full scale with its centre 5 mm to the right of the P1S bed centre. This keeps even the square bounding box clear of the printer exclusion area. Combined projects hold up to nine plates each.

## Bearing assemblies

**For the 24 mm 696 roller, print the [thin first layer project](parts/oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra/bearing_shoulder.3mf).** The original project and plate 7 of the combined set omit the 0.1 mm bearing lip in the tested 0.2 mm slice. Both remain available for comparison. The alternative changes only the first layer to 0.1 mm. `working_shoulder.py` checks the first two layers on both halves using the bore wall toolpaths, and writes `shoulder_check.json` when slicing. Verify that the printed lip survives removal from the bed.

Eight bearing designs generate illustrated books. The compact wheel takes a single print. The four split wheels take two complementary halves, located by X station in the native layout. Each extrusion roller has one source half with two independently indexed copies. Keep the centre coordinates, copy count, print slot and role in sync with the layout. The slot is 2 for teal PLA. The editable parent SCAD carries the recipe. Each child SCAD embeds the corresponding native facets for standalone printing.

The [hardware records](source_file/assembly/provenance.json) identify the original OOMP models and revisions. The fit stage measures both bearing diameters, shoulder heights, screw stations and hardware clearance against the exported print meshes. The split wheels use four modelled M3 × 10 mm countersunk screws. Their tips extend 1.45 mm past the rim faces. The tyre and the axle hardware are separate. Verify retention and running clearance on a real print.

The assembly stage exports a CSV inventory, fit report, rendered panels, an A4 PDF and an offline HTML copy with embedded PDF. GitHub Pages publishes the HTML viewers on main. Each printed part has direct downloads alongside its short links. External short links require the redirect service to reindex the release.

## Blender cover

[working_hero.py](working_hero.py) selects the production meshes and launches [the studio script](presentation/scripts/wheel_studio.py) in a fresh Blender process. The scene contains the wheel meshes, illustrative O-rings and bearing races, three area lights, a seamless floor and an orthographic camera. Open [wheels.blend](presentation/wheels.blend) and press F12 to render it directly. Each wheel is parented to an empty for repositioning. The tyre and bearing hardware is for illustration only.

Edit the wheel placements, materials or lighting in the studio script to retain changes across rebuilds. The unfiltered build refreshes the cover when a source mesh, script or render setting changes. A filtered build leaves the cover and combined catalogue alone. The [studio manifest](presentation/studio.json) records the source IDs and file hashes. A quick preview can also use the comparison STLs from `action_make_scad.py` if the production meshes are missing.

## Migration reference

The [former project](https://github.com/oomlout/oomlout_oobb_part_wheel) contained a disabled sample plate. The nine original designs come from [the v4 wheel list](https://github.com/oomlout/oomlout_oobb_version_4/blob/41f5386997faef4473c959dfb8c929864d7bf697/oobb_make_sets.py#L806) and [published CAD](https://github.com/oomlout/oomlout_oobb_version_4_generated_parts/tree/654a21d735523b3a7b14c07f2363fa6f108d15d5/parts). Earlier duplicate names with repeated suffixes are excluded.

The print origin sits on the bed. The original split bearing wheels contain two complementary halves. Each roller STL contains one half oriented with the wide face down. Each roller plate contains two copies. The 314 O-ring wheel retains its solid centre. The stepped nut bridge cutters overlap by 0.01 mm to avoid coincident surfaces. The groove is cut last to keep the native cuts stable.

The thin shoulder on the 24 mm 696 roller and the taper intersecting the 606 seat on the 24 mm 606 roller deserve a physical fit check. A successful slice checks the file and toolpath generation. It cannot establish printed fit, retention or running clearance.
