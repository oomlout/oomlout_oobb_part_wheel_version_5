<!-- oobb-presentation:start -->
# 44 mm grooved wheel

<!-- workshop:start -->
This 44 mm split rim captures a 606 bearing between two halves. Allow extra clearance for the optional 5 mm round-section tyre.

[Standard 3MF](working.3mf) · [Open assembly guide](https://oomlout.github.io/oomlout_oobb_part_wheel_version_5/parts/oobb_part_wheel_3_diameter_9_mm_depth_606_bearing/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Native STL](3dpr_solidcraft.stl) · [Nominal STEP](true.step)

**Before you print** — Turn one half over and align each countersink with a nut pocket. Allow about 1.5 mm beyond each face for the tips of the four M3 × 10 mm countersunk screws.

[Recreate this exact design](README_AI.md) · [Project overview](../../README.md)
<!-- workshop:end -->

[Interactive guide](https://oomlout.github.io/oomlout_oobb_part_wheel_version_5/parts/oobb_part_wheel_3_diameter_9_mm_depth_606_bearing/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Download offline HTML](https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/raw/refs/heads/main/parts/oobb_part_wheel_3_diameter_9_mm_depth_606_bearing/assembly/assembly_instructions.html) · [Parts CSV](assembly/parts.csv) · [Print project](working.3mf) · [STL](3dpr_solidcraft.stl) · [STEP](3dpr.step) · [SolidCraft](3dpr.solidcraft) · [OpenSCAD](3dpr.scad) · [Build notes](README_AI.md)

AI-generated CAD images and instructions. Errors possible.

## Summary

A split wheel with a central 606 bearing seat and mounting holes on the OOBB grid. The rim has a groove for an optional 5 mm round-section tyre.

[![44 mm grooved wheel in profile and in print orientation](3dpr_presentation.png)](3dpr_presentation.png)

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

## Details

Full OOMP ID `oobb_part_wheel_3_diameter_9_mm_depth_606_bearing`

[Part folder](./) · [OOBB navigation](../../navigation_oobb/oobb/part/wheel/) · [Taxonomy leaf](../../navigation_oobb/oobb/part/wheel/3_diameter/9_mm_depth/606_bearing/part/)

| Dimension | Value |
| --- | --- |
| Outside diameter | 44 mm |
| Nominal wheel depth | 9 mm |
| Bearing | 606 |
| Pieces per wheel | 2 |
| Groove section | 5 mm |

Use the [print-adjusted STL](3dpr_solidcraft.stl) for printing. The [nominal model](true.step) and [nominal views](true_presentation.png) show the design without print allowances.

<details>
<summary>Full OOMP metadata</summary>

```yaml
assembly_required: true
bip_39_2_word_array:
- tip
- recipe
bip_39_2_word_no_space: tiprecipe
bip_39_2_word_space: tip recipe
bip_39_2_word_underscore: tip_recipe
bip_39_3_word_array:
- tip
- recipe
- crouch
bip_39_3_word_no_space: tiprecipecrouch
bip_39_3_word_space: tip recipe crouch
bip_39_3_word_underscore: tip_recipe_crouch
bip_39_4_word_array:
- tip
- recipe
- crouch
- crucial
bip_39_4_word_no_space: tiprecipecrouchcrucial
bip_39_4_word_space: tip recipe crouch crucial
bip_39_4_word_underscore: tip_recipe_crouch_crucial
bip_39_full_array:
- tip
- recipe
- crouch
- crucial
- text
- west
- renew
- erode
- wild
- only
- tuna
- helmet
bip_39_full_no_space: tiprecipecrouchcrucialtextwestrenewerodewildonlytunahelmet
bip_39_full_space: tip recipe crouch crucial text west renew erode wild only tuna
  helmet
bip_39_full_underscore: tip_recipe_crouch_crucial_text_west_renew_erode_wild_only_tuna_helmet
bodies_per_stl: 2
copies: 1
cut_stock: false
directory: parts/oobb_part_wheel_3_diameter_9_mm_depth_606_bearing
fit:
  bearing_id: 6
  bearing_od: 17
  bearing_width: 6
  countersink_depth: 1.9
  countersink_radius: 3.6
  evidence: Production mesh sections, working_scad.get_wheel and OOMP display models.
    All dimensions in mm.
  head_radius: 3
  head_recess: 0.45
  nut_across_flats: 5.5
  nut_corner_radius: 3.462
  nut_depth: 2.5
  nut_thickness: 2.4
  opening_diameter: 14.575
  printed_bore: 3.6
  screw_length: 10
  seat_diameter: 17.15
  shoulder: 1.5
guide:
  hardware:
    bearing:
      id: hardware_bearing_600_series_606_size_6_mm_id_17_mm_od_6_mm_depth
      material: steel
      name: 606 bearing
      quantity: 1
      repo: oomp_bearing_version_5
    nut:
      id: hardware_nut_m3
      material: steel
      name: M3 hex nut
      quantity: 4
      repo: oomp_hardware_bolt_version_5
    screw:
      id: hardware_screw_countersunk_hex_head_black_m3_diameter_10_mm_length
      material: steel
      name: M3 x 10 mm countersunk screw
      quantity: 4
      repo: oomp_hardware_screw_version_5
  notes:
  - Print one plate in teal PLA using the supplied orientation. Clear loose strands
    from the bearing seat.
  - Fit is based on CAD. Check clearances on a trial print. Never force a bearing
    into a tight seat.
  - 606 bearing. Inside diameter 6 mm, outside diameter 17 mm, width 6 mm. The mounting
    axle is separate.
  - The proposed M3 x 10 mm screws leave about 1.5 mm of exposed tip on each side.
    Allow space for these tips.
  - The optional 5 mm round tyre is separate. Measured groove root diameter 39 mm.
    Check retention before use.
  steps:
  - action: Lay the left print pocket up. Check the shoulder. Lower the bearing squarely
      into the central recess.
    add:
    - lower
    - bearing
    move:
      bearing:
      - 0
      - 0
      - 10
    title: Seat the 606 bearing
  - action: Flip the right print over. Align its round countersinks with the hex pockets
      underneath. Close the halves around the bearing.
    add:
    - upper
    move:
      upper:
      - 0
      - 0
      - 14
    title: Match the halves
  - action: Start two screws in the countersinks on the upper face. Hold the matching
      nuts in the hex pockets below. Leave both loose.
    add:
    - screw_1
    - screw_2
    - nut_1
    - nut_2
    eye:
    - 0.65
    - -1.45
    - 1.5
    move:
      nut_1:
      - 0
      - 0
      - -5
      nut_2:
      - 0
      - 0
      - -5
      screw_1:
      - 0
      - 0
      - 8
      screw_2:
      - 0
      - 0
      - 8
    title: First pair
  - action: Turn the wheel over. Fit the other two screws and nuts in reverse. Tighten
      all four evenly. Check the inner race turns freely.
    add:
    - screw_3
    - screw_4
    - nut_3
    - nut_4
    eye:
    - 0.65
    - -1.45
    - -1.5
    move:
      nut_3:
      - 0
      - 0
      - 5
      nut_4:
      - 0
      - 0
      - 5
      screw_3:
      - 0
      - 0
      - -8
      screw_4:
      - 0
      - 0
      - -8
    title: Reverse pair
  subtitle: 606 bearing   /   Grooved rim
  title: 44 mm split wheel
id: oobb_part_wheel_3_diameter_9_mm_depth_606_bearing
id_no_class: oobb_part_wheel_3_diameter_9_mm_depth_606_bearing
id_no_size: oobb_part_wheel_3_diameter_9_mm_depth_606_bearing
id_no_type: oobb_part_wheel_3_diameter_9_mm_depth_606_bearing
link_github: https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/tree/main/parts/oobb_part_wheel_3_diameter_9_mm_depth_606_bearing
link_main: https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/tree/main/parts/oobb_part_wheel_3_diameter_9_mm_depth_606_bearing
link_redirect: https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/tree/main/parts/oobb_part_wheel_3_diameter_9_mm_depth_606_bearing
md5: e29674d09a3dfbf2ed8a64fb1363a9b5
md5_10: e29674d09a
md5_10_upper: E29674D09A
md5_5: e2967
md5_5_upper: E2967
md5_6: e29674
md5_6_alpha: 8ua2cj
md5_6_alpha_legacy: 8ua2c
md5_6_alpha_upper: 8UA2CJ
md5_6_upper: E29674
name: Oobb Part Wheel 3 Diameter 9 Mm Depth 606 Bearing
name_no_class: Oobb Part Wheel 3 Diameter 9 Mm Depth 606 Bearing
name_no_size: Oobb Part Wheel 3 Diameter 9 Mm Depth 606 Bearing
name_no_type: Oobb Part Wheel 3 Diameter 9 Mm Depth 606 Bearing
name_proper: 44 mm grooved wheel
oobb_details:
  bearing: '606'
  depth: 9
  diameter: 3
  extra: ''
  groove: 5
  oobb_name: wheel
  oobb_type: wheel
  oring_type: ''
  outside_mm: 44
  pitch: 15
  printed_pieces:
  - centre_x_mm: 0
    index: 1
    name: Lower half
    plate: 1
    role: lower
    slot: 2
  - centre_x_mm: 60
    index: 2
    name: Upper half
    plate: 1
    role: upper
    slot: 2
  roller: false
  run_scad: true
  run_solidcraft: true
  split: true
oobb_type: wheel
oomp_key: oomp_oobb_part_wheel_3_diameter_9_mm_depth_606_bearing
printed_alpha: 8ua2cj
printed_bip39: tip_recipe_crouch_crucial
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
taxonomy_4: 3_diameter
taxonomy_4_capital: 3 Diameter
taxonomy_4_first_letter: '3'
taxonomy_4_first_letter_upper: '3'
taxonomy_4_length_1: '3'
taxonomy_4_length_2: '3_'
taxonomy_4_length_3: 3_d
taxonomy_4_length_4: 3_di
taxonomy_4_length_5: 3_dia
taxonomy_4_upper: 3_DIAMETER
taxonomy_4_upper_length_1: '3'
taxonomy_4_upper_length_2: '3_'
taxonomy_4_upper_length_3: 3_D
taxonomy_4_upper_length_4: 3_DI
taxonomy_4_upper_length_5: 3_DIA
taxonomy_5: 9_mm_depth
taxonomy_5_capital: 9 mm Depth
taxonomy_5_first_letter: '9'
taxonomy_5_first_letter_upper: '9'
taxonomy_5_length_1: '9'
taxonomy_5_length_2: '9_'
taxonomy_5_length_3: 9_m
taxonomy_5_length_4: 9_mm
taxonomy_5_length_5: 9_mm_
taxonomy_5_upper: 9_MM_DEPTH
taxonomy_5_upper_length_1: '9'
taxonomy_5_upper_length_2: '9_'
taxonomy_5_upper_length_3: 9_M
taxonomy_5_upper_length_4: 9_MM
taxonomy_5_upper_length_5: 9_MM_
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

One 606 bearing, four M3 × 10 mm countersunk screws and four M3 hex nuts. Allow about 1.5 mm of screw tip clearance on each face.

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | 44 mm grooved wheel | 2 | Print the matched pair with the bearing pockets facing up. |

[Plate details (YAML)](plates.yaml)

### Individual prints

| Preview | Piece | Plate | Code | Files |
| --- | --- | --- | --- | --- |
| [<img src="part_1/3dpr.png" alt="Lower half" width="104">](part_1/) | [Lower half](part_1/) | 1 | [8ua2cj_1](https://oom.lt/a/8ua2cj_1) | [STL](part_1/3dpr.stl) · [SCAD](part_1/3dpr.scad) · [PNG](part_1/3dpr.png) |
| [<img src="part_2/3dpr.png" alt="Upper half" width="104">](part_2/) | [Upper half](part_2/) | 1 | [8ua2cj_2](https://oom.lt/a/8ua2cj_2) | [STL](part_2/3dpr.stl) · [SCAD](part_2/3dpr.scad) · [PNG](part_2/3dpr.png) |

### Purchased hardware

- 1 × [606 bearing](https://github.com/oomlout/oomp_bearing_version_5/tree/main/parts/hardware_bearing_600_series_606_size_6_mm_id_17_mm_od_6_mm_depth)
- 4 × [M3 hex nut](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m3)
- 4 × [M3 x 10 mm countersunk screw](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_countersunk_hex_head_black_m3_diameter_10_mm_length)

Use the part names for direct links if a short code is unavailable.

## Assembly

[Interactive guide](https://oomlout.github.io/oomlout_oobb_part_wheel_version_5/parts/oobb_part_wheel_3_diameter_9_mm_depth_606_bearing/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Download offline HTML](https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/raw/refs/heads/main/parts/oobb_part_wheel_3_diameter_9_mm_depth_606_bearing/assembly/assembly_instructions.html) · [Parts CSV](assembly/parts.csv)

[<img src="assembly/assembled.png" width="480" alt="Assembled wheel">](assembly/assembled.png)

- Print one plate in teal PLA using the supplied orientation. Clear loose strands from the bearing seat.
- Fit is based on CAD. Check clearances on a trial print. Never force a bearing into a tight seat.
- 606 bearing. Inside diameter 6 mm, outside diameter 17 mm, width 6 mm. The mounting axle is separate.
- The proposed M3 x 10 mm screws leave about 1.5 mm of exposed tip on each side. Allow space for these tips.
- The optional 5 mm round tyre is separate. Measured groove root diameter 39 mm. Check retention before use.

### 1. Seat the 606 bearing

Lay the left print pocket up. Check the shoulder. Lower the bearing squarely into the central recess.

- 1 × [Lower half](part_1/) ([8ua2cj_1](https://oom.lt/a/8ua2cj_1))
- 1 × [606 bearing](https://github.com/oomlout/oomp_bearing_version_5/tree/main/parts/hardware_bearing_600_series_606_size_6_mm_id_17_mm_od_6_mm_depth) ([6jee9a](https://oom.lt/a/6jee9a))

[<img src="assembly/cards/step_01.png" width="500" alt="Seat the 606 bearing">](assembly/cards/step_01.png)

### 2. Match the halves

Flip the right print over. Align its round countersinks with the hex pockets underneath. Close the halves around the bearing.

- 1 × [Upper half](part_2/) ([8ua2cj_2](https://oom.lt/a/8ua2cj_2))

[<img src="assembly/cards/step_02.png" width="500" alt="Match the halves">](assembly/cards/step_02.png)

### 3. First pair

Start two screws in the countersinks on the upper face. Hold the matching nuts in the hex pockets below. Leave both loose.

- 2 × [M3 x 10 mm countersunk screw](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_countersunk_hex_head_black_m3_diameter_10_mm_length) ([9z21wl](https://oom.lt/a/9z21wl))
- 2 × [M3 hex nut](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m3) ([3vb5bz](https://oom.lt/a/3vb5bz))

[<img src="assembly/cards/step_03.png" width="500" alt="First pair">](assembly/cards/step_03.png)

### 4. Reverse pair

Turn the wheel over. Fit the other two screws and nuts in reverse. Tighten all four evenly. Check the inner race turns freely.

- 2 × [M3 x 10 mm countersunk screw](https://github.com/oomlout/oomp_hardware_screw_version_5/tree/main/parts/hardware_screw_countersunk_hex_head_black_m3_diameter_10_mm_length) ([9z21wl](https://oom.lt/a/9z21wl))
- 2 × [M3 hex nut](https://github.com/oomlout/oomp_hardware_bolt_version_5/tree/main/parts/hardware_nut_m3) ([3vb5bz](https://oom.lt/a/3vb5bz))

[<img src="assembly/cards/step_04.png" width="500" alt="Reverse pair">](assembly/cards/step_04.png)

Physical fit has not been tested. [CAD clearance report](fit_checks.json) · [Assembly record](assembly/assembly_manifest.json) · [Printed piece codes](pieces.json)
<!-- oobb-presentation:end -->
