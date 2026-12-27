"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_wheel_3_diameter_6_mm_depth_plain_m6_smooth"


ASSETS = ROOT / "showcase/models"


def arrange(**kwargs):
    bench(205)
    for y in (-15,15):
        mesh(ASSETS/"rail.stl","black",(0,y,15))
    mesh(ASSETS/"deck.stl","yellow",(0,0,29),(0,0,90))
    for x in (-30,30):
        for side in (-1,1):
            mesh(PART/"3dpr_solidcraft.stl","teal",(x,side*26,0),(90,0,0),seat=True)
        hardware("bolt65",(x,-29,22),(90,0,0))
        hardware("nut6",(x,29,22),(-90,0,0))
    for x in (-15,15):
        for y in (-15,15):
            hardware("bolt30",(x,y,35))
            hardware("nut6",(x,y,9.8))
    camera(194,(0,0,22),(.74,-1.6,.86))
