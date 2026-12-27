<!-- oobb-presentation:start -->
# 25.25 mm grooved wheel

<!-- workshop:start -->
The 25.25 mm wheel accepts a 606 bearing from one side and a 5 mm round-section tyre.

[Standard 3MF](working.3mf) · [Open assembly guide](https://oomlout.github.io/oomlout_oobb_part_wheel_version_5/parts/oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Native STL](3dpr_solidcraft.stl) · [Nominal STEP](true.step)

**Before you print** — Insert the bearing through the larger opening. Check that the inner race clears the retaining lip.

[Recreate this exact design](README_AI.md) · [Project overview](../../README.md)
<!-- workshop:end -->

[Interactive guide](https://oomlout.github.io/oomlout_oobb_part_wheel_version_5/parts/oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Download offline HTML](https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/raw/refs/heads/main/parts/oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing/assembly/assembly_instructions.html) · [Parts CSV](assembly/parts.csv) · [Print project](working.3mf) · [STL](3dpr_solidcraft.stl) · [STEP](3dpr.step) · [SolidCraft](3dpr.solidcraft) · [OpenSCAD](3dpr.scad) · [Build notes](README_AI.md)

AI-generated CAD images and instructions. Errors possible.

## Summary

A compact wheel with a 5 mm round-section tyre groove and a 606 bearing pocket that opens on one side.

[![25.25 mm grooved wheel in profile and in print orientation](3dpr_presentation.png)](3dpr_presentation.png)

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

## Details

Full OOMP ID `oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing`

[Part folder](./) · [OOBB navigation](../../navigation_oobb/oobb/part/wheel/) · [Taxonomy leaf](../../navigation_oobb/oobb/part/wheel/1d75_diameter/7d5_mm_depth/606_bearing/part/)

| Dimension | Value |
| --- | --- |
| Outside diameter | 25.25 mm |
| Nominal wheel depth | 7.5 mm |
| Bearing | 606 |
| Pieces per wheel | 1 |
| Groove section | 5 mm |

Use the [print-adjusted STL](3dpr_solidcraft.stl) for printing. The [nominal model](true.step) and [nominal views](true_presentation.png) show the design without print allowances.

<details>
<summary>Full OOMP metadata</summary>

```yaml
assembly_required: true
bip_39_2_word_array:
- first
- long
bip_39_2_word_no_space: firstlong
bip_39_2_word_space: first long
bip_39_2_word_underscore: first_long
bip_39_3_word_array:
- first
- long
- chronic
bip_39_3_word_no_space: firstlongchronic
bip_39_3_word_space: first long chronic
bip_39_3_word_underscore: first_long_chronic
bip_39_4_word_array:
- first
- long
- chronic
- busy
bip_39_4_word_no_space: firstlongchronicbusy
bip_39_4_word_space: first long chronic busy
bip_39_4_word_underscore: first_long_chronic_busy
bip_39_full_array:
- first
- long
- chronic
- busy
- model
- rescue
- drill
- clap
- trouble
- develop
- boy
- gather
bip_39_full_no_space: firstlongchronicbusymodelrescuedrillclaptroubledevelopboygather
bip_39_full_space: first long chronic busy model rescue drill clap trouble develop
  boy gather
bip_39_full_underscore: first_long_chronic_busy_model_rescue_drill_clap_trouble_develop_boy_gather
bodies_per_stl: 1
copies: 1
cut_stock: false
directory: parts/oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing
fit:
  bearing_id: 6
  bearing_od: 17
  bearing_width: 6
  evidence: Production mesh sections, working_scad.get_wheel and OOMP display models.
    All dimensions in mm.
  opening_diameter: 14.575
  seat_diameter: 17.15
  shoulder: 0.75
guide:
  hardware:
    bearing:
      id: hardware_bearing_600_series_606_size_6_mm_id_17_mm_od_6_mm_depth
      material: steel
      name: 606 bearing
      quantity: 1
      repo: oomp_bearing_version_5
  notes:
  - Print one plate in teal PLA using the supplied orientation. Clear loose strands
    from the bearing seat.
  - Fit is based on CAD. Check clearances on a trial print. Never force a bearing
    into a tight seat.
  - 606 bearing. Inside diameter 6 mm, outside diameter 17 mm, width 6 mm. The mounting
    axle is separate.
  - The optional 5 mm round tyre is separate. Measured groove root diameter 20.25
    mm. Check retention before use.
  steps:
  - action: Put the flat print on a level surface. The larger central opening faces
      up. Check the retaining shoulder below it.
    add:
    - body
    move: {}
    title: Find the pocket
  - action: Lower the 606 bearing squarely into the opening. Press only on the outer
      race. Stop at the shoulder.
    add:
    - bearing
    move:
      bearing:
      - 0
      - 0
      - 9
    title: Seat the bearing
  - action: Turn the wheel over. Check the inner race clears the lip and rotates freely.
      Test on your 6 mm axle.
    add: []
    eye:
    - 0.4
    - -1.45
    - -1.6
    move: {}
    title: Check the inner race
  subtitle: 606 bearing   /   6 mm axle
  title: 25.25 mm wheel
id: oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing
id_no_class: oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing
id_no_size: oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing
id_no_type: oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing
link_github: https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/tree/main/parts/oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing
link_main: https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/tree/main/parts/oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing
link_redirect: https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/tree/main/parts/oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing
md5: 577078a18f98e96e50b94ee907906ab0
md5_10: 577078a18f
md5_10_upper: 577078A18F
md5_5: '57707'
md5_5_upper: '57707'
md5_6: '577078'
md5_6_alpha: 3etmgu
md5_6_alpha_legacy: 3etmg
md5_6_alpha_upper: 3ETMGU
md5_6_upper: '577078'
name: Oobb Part Wheel 1D75 Diameter 7D5 Mm Depth 606 Bearing
name_no_class: Oobb Part Wheel 1D75 Diameter 7D5 Mm Depth 606 Bearing
name_no_size: Oobb Part Wheel 1D75 Diameter 7D5 Mm Depth 606 Bearing
name_no_type: Oobb Part Wheel 1D75 Diameter 7D5 Mm Depth 606 Bearing
name_proper: 25.25 mm grooved wheel
oobb_details:
  bearing: '606'
  depth: 7.5
  diameter: 1.75
  extra: ''
  groove: 5
  oobb_name: wheel
  oobb_type: wheel
  oring_type: ''
  outside_mm: 25.25
  pitch: 15
  printed_pieces:
  - centre_x_mm: 0
    index: 1
    name: Wheel body
    plate: 1
    role: body
    slot: 2
  roller: false
  run_scad: true
  run_solidcraft: true
  split: false
oobb_type: wheel
oomp_key: oomp_oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing
printed_alpha: 3etmgu
printed_bip39: first_long_chronic_busy
taxonomy_1: oobb
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: ''
taxonomy_15: ''
taxonomy_1_capital: Oobb
taxonomy_1_first_letter: o
taxonomy_1_first_letter_upper: O
taxonomy_1_length_1: o
taxonomy_1_length_2: oo
taxonomy_1_length_3: oob
taxonomy_1_length_4: oobb
taxonomy_1_length_5: oobb
taxonomy_1_upper: OOBB
taxonomy_1_upper_length_1: O
taxonomy_1_upper_length_2: OO
taxonomy_1_upper_length_3: OOB
taxonomy_1_upper_length_4: OOBB
taxonomy_1_upper_length_5: OOBB
taxonomy_2: part
taxonomy_2_capital: Part
taxonomy_2_first_letter: p
taxonomy_2_first_letter_upper: P
taxonomy_2_length_1: p
taxonomy_2_length_2: pa
taxonomy_2_length_3: par
taxonomy_2_length_4: part
taxonomy_2_length_5: part
taxonomy_2_upper: PART
taxonomy_2_upper_length_1: P
taxonomy_2_upper_length_2: PA
taxonomy_2_upper_length_3: PAR
taxonomy_2_upper_length_4: PART
taxonomy_2_upper_length_5: PART
taxonomy_3: wheel
taxonomy_3_capital: Wheel
taxonomy_3_first_letter: w
taxonomy_3_first_letter_upper: W
taxonomy_3_length_1: w
taxonomy_3_length_2: wh
taxonomy_3_length_3: whe
taxonomy_3_length_4: whee
taxonomy_3_length_5: wheel
taxonomy_3_upper: WHEEL
taxonomy_3_upper_length_1: W
taxonomy_3_upper_length_2: WH
taxonomy_3_upper_length_3: WHE
taxonomy_3_upper_length_4: WHEE
taxonomy_3_upper_length_5: WHEEL
taxonomy_4: 1d75_diameter
taxonomy_4_capital: 1D75 Diameter
taxonomy_4_first_letter: '1'
taxonomy_4_first_letter_upper: '1'
taxonomy_4_length_1: '1'
taxonomy_4_length_2: 1d
taxonomy_4_length_3: 1d7
taxonomy_4_length_4: 1d75
taxonomy_4_length_5: 1d75_
taxonomy_4_upper: 1D75_DIAMETER
taxonomy_4_upper_length_1: '1'
taxonomy_4_upper_length_2: 1D
taxonomy_4_upper_length_3: 1D7
taxonomy_4_upper_length_4: 1D75
taxonomy_4_upper_length_5: 1D75_
taxonomy_5: 7d5_mm_depth
taxonomy_5_capital: 7D5 mm Depth
taxonomy_5_first_letter: '7'
taxonomy_5_first_letter_upper: '7'
taxonomy_5_length_1: '7'
taxonomy_5_length_2: 7d
taxonomy_5_length_3: 7d5
taxonomy_5_length_4: 7d5_
taxonomy_5_length_5: 7d5_m
taxonomy_5_upper: 7D5_MM_DEPTH
taxonomy_5_upper_length_1: '7'
taxonomy_5_upper_length_2: 7D
taxonomy_5_upper_length_3: 7D5
taxonomy_5_upper_length_4: 7D5_
taxonomy_5_upper_length_5: 7D5_M
taxonomy_6: 606_bearing
taxonomy_6_capital: 606 Bearing
taxonomy_6_first_letter: '6'
taxonomy_6_first_letter_upper: '6'
taxonomy_6_length_1: '6'
taxonomy_6_length_2: '60'
taxonomy_6_length_3: '606'
taxonomy_6_length_4: '606_'
taxonomy_6_length_5: 606_b
taxonomy_6_upper: 606_BEARING
taxonomy_6_upper_length_1: '6'
taxonomy_6_upper_length_2: '60'
taxonomy_6_upper_length_3: '606'
taxonomy_6_upper_length_4: '606_'
taxonomy_6_upper_length_5: 606_B
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
```

</details>

## Parts

One printed wheel and one 606 bearing.

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | 25.25 mm grooved wheel | 1 | Keep the open bearing seat facing up. |

[Plate details (YAML)](plates.yaml)

### Individual prints

| Preview | Piece | Plate | Code | Files |
| --- | --- | --- | --- | --- |
| [<img src="part_1/3dpr.png" alt="Wheel body" width="104">](part_1/) | [Wheel body](part_1/) | 1 | [3etmgu_1](https://oom.lt/a/3etmgu_1) | [STL](part_1/3dpr.stl) · [SCAD](part_1/3dpr.scad) · [PNG](part_1/3dpr.png) |

### Purchased hardware

- 1 × [606 bearing](https://github.com/oomlout/oomp_bearing_version_5/tree/main/parts/hardware_bearing_600_series_606_size_6_mm_id_17_mm_od_6_mm_depth)

Use the part names for direct links if a short code is unavailable.

## Assembly

[Interactive guide](https://oomlout.github.io/oomlout_oobb_part_wheel_version_5/parts/oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Download offline HTML](https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/raw/refs/heads/main/parts/oobb_part_wheel_1d75_diameter_7d5_mm_depth_606_bearing/assembly/assembly_instructions.html) · [Parts CSV](assembly/parts.csv)

[<img src="assembly/assembled.png" width="480" alt="Assembled wheel">](assembly/assembled.png)

- Print one plate in teal PLA using the supplied orientation. Clear loose strands from the bearing seat.
- Fit is based on CAD. Check clearances on a trial print. Never force a bearing into a tight seat.
- 606 bearing. Inside diameter 6 mm, outside diameter 17 mm, width 6 mm. The mounting axle is separate.
- The optional 5 mm round tyre is separate. Measured groove root diameter 20.25 mm. Check retention before use.

### 1. Find the pocket

Put the flat print on a level surface. The larger central opening faces up. Check the retaining shoulder below it.

- 1 × [Wheel body](part_1/) ([3etmgu_1](https://oom.lt/a/3etmgu_1))

[<img src="assembly/cards/step_01.png" width="500" alt="Find the pocket">](assembly/cards/step_01.png)

### 2. Seat the bearing

Lower the 606 bearing squarely into the opening. Press only on the outer race. Stop at the shoulder.

- 1 × [606 bearing](https://github.com/oomlout/oomp_bearing_version_5/tree/main/parts/hardware_bearing_600_series_606_size_6_mm_id_17_mm_od_6_mm_depth) ([6jee9a](https://oom.lt/a/6jee9a))

[<img src="assembly/cards/step_02.png" width="500" alt="Seat the bearing">](assembly/cards/step_02.png)

### 3. Check the inner race

Turn the wheel over. Check the inner race clears the lip and rotates freely. Test on your 6 mm axle.


[<img src="assembly/cards/step_03.png" width="500" alt="Check the inner race">](assembly/cards/step_03.png)

Physical fit has not been tested. [CAD clearance report](fit_checks.json) · [Assembly record](assembly/assembly_manifest.json) · [Printed piece codes](pieces.json)
<!-- oobb-presentation:end -->
