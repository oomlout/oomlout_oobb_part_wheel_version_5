"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth"


def arrange(**kwargs):
    bench(205)
    box("Chassis","black",(0,0,27),(85,42,10),3)
    for x in (-31,31):
        for side in (-1,1):
            mesh(PART/"3dpr_solidcraft.stl","teal",(x,side*26,0),(90,0,0),seat=True)
        hardware("bolt65",(x,-29,22),(90,0,0))
        hardware("nut6",(x,29,22),(-90,0,0))
    box("Payload deck","teal",(0,0,34),(58,38,4),1.2)
    for x in (-19,19):
        for y in (-13,13):hardware("cap12",(x,y,36),shade="black")
    camera(205,(0,0,22),(.74,-1.6,.86))
