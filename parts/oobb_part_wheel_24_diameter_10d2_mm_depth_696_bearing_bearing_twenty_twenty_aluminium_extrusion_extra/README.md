<!-- oobb-presentation:start -->
# 24 mm extrusion roller (696)

<!-- workshop:start -->
Use two halves and two 696 bearings for this 24 mm roller on 20 × 20 mm extrusion. The STL models one half. The print project supplies both.

[Print with 0.1 mm first layer](bearing_shoulder.3mf) · [Compare shoulder slices](shoulder_check.json) · [Standard 3MF](working.3mf) · [Open assembly guide](https://oomlout.github.io/oomlout_oobb_part_wheel_version_5/parts/oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Native STL](3dpr_solidcraft.stl) · [Nominal STEP](true.step)

**Before you print** — Print bearing_shoulder.3mf. Its 0.1 mm first layer retains both shoulders. The standard 0.2 mm slice loses them. Inspect both inner lips before fitting the bearings.

[Recreate this exact design](README_AI.md) · [Project overview](../../README.md)
<!-- workshop:end -->

**[Print with 0.1 mm first layer](bearing_shoulder.3mf)** · [Toolpath comparison](shoulder_check.json)

The 0.2 mm standard slice omits both bearing shoulders. Use the project above.

[Interactive guide](https://oomlout.github.io/oomlout_oobb_part_wheel_version_5/parts/oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Download offline HTML](https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/raw/refs/heads/main/parts/oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra/assembly/assembly_instructions.html) · [Parts CSV](assembly/parts.csv) · [Standard project for comparison](working.3mf) · [STL](3dpr_solidcraft.stl) · [STEP](3dpr.step) · [SolidCraft](3dpr.solidcraft) · [OpenSCAD](3dpr.scad) · [Build notes](README_AI.md)

AI-generated CAD images and instructions. Errors possible.

## Summary

A tapered roller for 20 × 20 mm aluminium extrusion. Each half takes one 696 bearing.

[![24 mm extrusion roller (696) in profile and in print orientation](3dpr_presentation.png)](3dpr_presentation.png)

This is an entirely AI-generated coding project. The source code is largely unreadable by humans, but usable generated files are included. It is published so others can use their own AI tools to understand, modify and regenerate the design.

## Details

Full OOMP ID `oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra`

[Part folder](./) · [OOBB navigation](../../navigation_oobb/oobb/part/wheel/) · [Taxonomy leaf](../../navigation_oobb/oobb/part/wheel/24_diameter/10d2_mm_depth/696_bearing/bearing_twenty_twenty_aluminium_extrusion_extra/part/)

| Dimension | Value |
| --- | --- |
| Outside diameter | 24 mm |
| Nominal wheel depth | 10.2 mm |
| Bearing | 696 |
| Pieces per wheel | 2 |

Use the [print-adjusted STL](3dpr_solidcraft.stl) for printing. The [nominal model](true.step) and [nominal views](true_presentation.png) show the design without print allowances.

<details>
<summary>Full OOMP metadata</summary>

```yaml
assembly_required: true
bip_39_2_word_array:
- crane
- smooth
bip_39_2_word_no_space: cranesmooth
bip_39_2_word_space: crane smooth
bip_39_2_word_underscore: crane_smooth
bip_39_3_word_array:
- crane
- smooth
- tobacco
bip_39_3_word_no_space: cranesmoothtobacco
bip_39_3_word_space: crane smooth tobacco
bip_39_3_word_underscore: crane_smooth_tobacco
bip_39_4_word_array:
- crane
- smooth
- tobacco
- race
bip_39_4_word_no_space: cranesmoothtobaccorace
bip_39_4_word_space: crane smooth tobacco race
bip_39_4_word_underscore: crane_smooth_tobacco_race
bip_39_full_array:
- crane
- smooth
- tobacco
- race
- pumpkin
- among
- tooth
- mosquito
- cigar
- awesome
- infant
- fiscal
bip_39_full_no_space: cranesmoothtobaccoracepumpkinamongtoothmosquitocigarawesomeinfantfiscal
bip_39_full_space: crane smooth tobacco race pumpkin among tooth mosquito cigar awesome
  infant fiscal
bip_39_full_underscore: crane_smooth_tobacco_race_pumpkin_among_tooth_mosquito_cigar_awesome_infant_fiscal
bodies_per_stl: 1
copies: 2
cut_stock: false
directory: parts/oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra
fit:
  bearing_id: 6
  bearing_od: 15
  bearing_width: 5
  evidence: Production mesh sections, working_scad.get_wheel and OOMP display models.
    All dimensions in mm.
  first_layer_mm: 0.1
  opening_diameter: 11.55
  seat_diameter: 15.1
  shoulder: 0.1
guide:
  hardware:
    bearing:
      id: hardware_bearing_600_series_696_size_6_mm_id_15_mm_od_5_mm_depth
      material: steel
      name: 696 bearing
      quantity: 2
      repo: oomp_bearing_version_5
  notes:
  - Use bearing_shoulder.3mf with its 0.1 mm first layer. The standard 0.2 mm slice
    misses both shoulders. Check both printed lips.
  - Print one plate in teal PLA using the supplied orientation. Clear loose strands
    from the bearing seat.
  - Fit is based on CAD. Check clearances on a trial print. Never force a bearing
    into a tight seat.
  - 696 bearing. Inside diameter 6 mm, outside diameter 15 mm, width 5 mm. The mounting
    axle is separate.
  - The axle and retention hardware depend on your frame. Keep the wide faces together
    during mounting.
  steps:
  - action: Take both copies from the plate. Bring the wide flat faces together. The
      two bearing openings face out.
    add:
    - lower
    - upper
    eye:
    - 1
    - -1.5
    - 0.8
    move:
      upper:
      - 0
      - 0
      - 8
    title: Match the faces
  - action: Support the halves. Lower one bearing into the upper opening. Apply pressure
      to the outer race only.
    add:
    - bearing_1
    move:
      bearing_1:
      - 0
      - 0
      - 8
    title: First bearing
  - action: Hold both halves together and turn them over. Seat the second bearing
      squarely in the remaining opening.
    add:
    - bearing_2
    eye:
    - 1
    - -1.45
    - -1.2
    move:
      bearing_2:
      - 0
      - 0
      - -8
    title: Second bearing
  - action: Keep both wide faces together on your 6 mm axle. Check that both halves
      roll freely before mounting on the extrusion.
    add: []
    eye:
    - 1
    - -1.5
    - 0.3
    move: {}
    title: Check alignment
  subtitle: 696 bearings   /   20 x 20 mm extrusion
  title: 24 mm roller
id: oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra
id_no_class: oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra
id_no_size: oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra
id_no_type: oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra
link_github: https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/tree/main/parts/oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra
link_main: https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/tree/main/parts/oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra
link_redirect: https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/tree/main/parts/oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra
md5: 32599f8cd83ada0ff9348028e211cd2b
md5_10: 32599f8cd8
md5_10_upper: 32599F8CD8
md5_5: '32599'
md5_5_upper: '32599'
md5_6: 32599f
md5_6_alpha: 1yq3jp
md5_6_alpha_legacy: 1yq3j
md5_6_alpha_upper: 1YQ3JP
md5_6_upper: 32599F
name: Oobb Part Wheel 24 Diameter 10D2 Mm Depth 696 Bearing Bearing Twenty Twenty
  Aluminium Extrusion Extra
name_no_class: Oobb Part Wheel 24 Diameter 10D2 Mm Depth 696 Bearing Bearing Twenty
  Twenty Aluminium Extrusion Extra
name_no_size: Oobb Part Wheel 24 Diameter 10D2 Mm Depth 696 Bearing Bearing Twenty
  Twenty Aluminium Extrusion Extra
name_no_type: Oobb Part Wheel 24 Diameter 10D2 Mm Depth 696 Bearing Bearing Twenty
  Twenty Aluminium Extrusion Extra
name_proper: 24 mm extrusion roller (696)
oobb_details:
  bearing: '696'
  depth: 10.2
  diameter: 24
  extra: bearing_twenty_twenty_aluminium_extrusion
  groove: 0
  oobb_name: wheel
  oobb_type: wheel
  oring_type: ''
  outside_mm: 24
  pitch: 15
  printed_pieces:
  - centre_x_mm: 0
    index: 1
    name: First roller half
    plate: 1
    role: lower
    slot: 2
    source: 3dpr_half
  - centre_x_mm: 0
    index: 2
    name: Second roller half
    plate: 1
    role: upper
    slot: 2
    source: 3dpr_half
  roller: true
  run_scad: true
  run_solidcraft: true
  split: false
oobb_type: wheel
oomp_key: oomp_oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra
printed_alpha: 1yq3jp
printed_bip39: crane_smooth_tobacco_race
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
taxonomy_4: 24_diameter
taxonomy_4_capital: 24 Diameter
taxonomy_4_first_letter: '2'
taxonomy_4_first_letter_upper: '2'
taxonomy_4_length_1: '2'
taxonomy_4_length_2: '24'
taxonomy_4_length_3: '24_'
taxonomy_4_length_4: 24_d
taxonomy_4_length_5: 24_di
taxonomy_4_upper: 24_DIAMETER
taxonomy_4_upper_length_1: '2'
taxonomy_4_upper_length_2: '24'
taxonomy_4_upper_length_3: '24_'
taxonomy_4_upper_length_4: 24_D
taxonomy_4_upper_length_5: 24_DI
taxonomy_5: 10d2_mm_depth
taxonomy_5_capital: 10D2 mm Depth
taxonomy_5_first_letter: '1'
taxonomy_5_first_letter_upper: '1'
taxonomy_5_length_1: '1'
taxonomy_5_length_2: '10'
taxonomy_5_length_3: 10d
taxonomy_5_length_4: 10d2
taxonomy_5_length_5: 10d2_
taxonomy_5_upper: 10D2_MM_DEPTH
taxonomy_5_upper_length_1: '1'
taxonomy_5_upper_length_2: '10'
taxonomy_5_upper_length_3: 10D
taxonomy_5_upper_length_4: 10D2
taxonomy_5_upper_length_5: 10D2_
taxonomy_6: 696_bearing
taxonomy_6_capital: 696 Bearing
taxonomy_6_first_letter: '6'
taxonomy_6_first_letter_upper: '6'
taxonomy_6_length_1: '6'
taxonomy_6_length_2: '69'
taxonomy_6_length_3: '696'
taxonomy_6_length_4: '696_'
taxonomy_6_length_5: 696_b
taxonomy_6_upper: 696_BEARING
taxonomy_6_upper_length_1: '6'
taxonomy_6_upper_length_2: '69'
taxonomy_6_upper_length_3: '696'
taxonomy_6_upper_length_4: '696_'
taxonomy_6_upper_length_5: 696_B
taxonomy_7: bearing_twenty_twenty_aluminium_extrusion_extra
taxonomy_7_capital: Bearing Twenty Twenty Aluminium Extrusion Extra
taxonomy_7_first_letter: b
taxonomy_7_first_letter_upper: B
taxonomy_7_length_1: b
taxonomy_7_length_2: be
taxonomy_7_length_3: bea
taxonomy_7_length_4: bear
taxonomy_7_length_5: beari
taxonomy_7_upper: BEARING_TWENTY_TWENTY_ALUMINIUM_EXTRUSION_EXTRA
taxonomy_7_upper_length_1: B
taxonomy_7_upper_length_2: BE
taxonomy_7_upper_length_3: BEA
taxonomy_7_upper_length_4: BEAR
taxonomy_7_upper_length_5: BEARI
taxonomy_8: ''
taxonomy_9: ''
```

</details>

## Parts

Two 696 bearings. Supply a 6 mm axle for your frame. The STL contains one half. The 3MF includes two copies. Use bearing_shoulder.3mf. The standard first layer omits both retaining lips.

### Print plates

Bambu Lab P1S · 0.4 mm nozzle · PLA

**[working.3mf](working.3mf)**

| Plate | Design | Pieces | Print notes |
| --- | --- | --- | --- |
| 1 | 24 mm extrusion roller (696) | 2 | Use bearing_shoulder.3mf from this design. The standard 0.2 mm first layer omits both 696 bearing lips. |

[Plate details (YAML)](plates.yaml)

### Individual prints

| Preview | Piece | Plate | Code | Files |
| --- | --- | --- | --- | --- |
| [<img src="part_1/3dpr.png" alt="First roller half" width="104">](part_1/) | [First roller half](part_1/) | 1 | [1yq3jp_1](https://oom.lt/a/1yq3jp_1) | [STL](part_1/3dpr.stl) · [SCAD](part_1/3dpr.scad) · [PNG](part_1/3dpr.png) |
| [<img src="part_2/3dpr.png" alt="Second roller half" width="104">](part_2/) | [Second roller half](part_2/) | 1 | [1yq3jp_2](https://oom.lt/a/1yq3jp_2) | [STL](part_2/3dpr.stl) · [SCAD](part_2/3dpr.scad) · [PNG](part_2/3dpr.png) |

### Purchased hardware

- 2 × [696 bearing](https://github.com/oomlout/oomp_bearing_version_5/tree/main/parts/hardware_bearing_600_series_696_size_6_mm_id_15_mm_od_5_mm_depth)

Use the part names for direct links if a short code is unavailable.

## Assembly

[Interactive guide](https://oomlout.github.io/oomlout_oobb_part_wheel_version_5/parts/oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra/assembly/assembly_instructions.html) · [Full assembly guide (PDF)](assembly/assembly_instructions.pdf) · [Download offline HTML](https://github.com/oomlout/oomlout_oobb_part_wheel_version_5/raw/refs/heads/main/parts/oobb_part_wheel_24_diameter_10d2_mm_depth_696_bearing_bearing_twenty_twenty_aluminium_extrusion_extra/assembly/assembly_instructions.html) · [Parts CSV](assembly/parts.csv)

[<img src="assembly/assembled.png" width="480" alt="Assembled wheel">](assembly/assembled.png)

- Use bearing_shoulder.3mf with its 0.1 mm first layer. The standard 0.2 mm slice misses both shoulders. Check both printed lips.
- Print one plate in teal PLA using the supplied orientation. Clear loose strands from the bearing seat.
- Fit is based on CAD. Check clearances on a trial print. Never force a bearing into a tight seat.
- 696 bearing. Inside diameter 6 mm, outside diameter 15 mm, width 5 mm. The mounting axle is separate.
- The axle and retention hardware depend on your frame. Keep the wide faces together during mounting.

### 1. Match the faces

Take both copies from the plate. Bring the wide flat faces together. The two bearing openings face out.

- 1 × [First roller half](part_1/) ([1yq3jp_1](https://oom.lt/a/1yq3jp_1))
- 1 × [Second roller half](part_2/) ([1yq3jp_2](https://oom.lt/a/1yq3jp_2))

[<img src="assembly/cards/step_01.png" width="500" alt="Match the faces">](assembly/cards/step_01.png)

### 2. First bearing

Support the halves. Lower one bearing into the upper opening. Apply pressure to the outer race only.

- 1 × [696 bearing](https://github.com/oomlout/oomp_bearing_version_5/tree/main/parts/hardware_bearing_600_series_696_size_6_mm_id_15_mm_od_5_mm_depth) ([4vgiyx](https://oom.lt/a/4vgiyx))

[<img src="assembly/cards/step_02.png" width="500" alt="First bearing">](assembly/cards/step_02.png)

### 3. Second bearing

Hold both halves together and turn them over. Seat the second bearing squarely in the remaining opening.

- 1 × [696 bearing](https://github.com/oomlout/oomp_bearing_version_5/tree/main/parts/hardware_bearing_600_series_696_size_6_mm_id_15_mm_od_5_mm_depth) ([4vgiyx](https://oom.lt/a/4vgiyx))

[<img src="assembly/cards/step_03.png" width="500" alt="Second bearing">](assembly/cards/step_03.png)

### 4. Check alignment

Keep both wide faces together on your 6 mm axle. Check that both halves roll freely before mounting on the extrusion.


[<img src="assembly/cards/step_04.png" width="500" alt="Check alignment">](assembly/cards/step_04.png)

Physical fit has not been tested. [CAD clearance report](fit_checks.json) · [Assembly record](assembly/assembly_manifest.json) · [Printed piece codes](pieces.json)
<!-- oobb-presentation:end -->
