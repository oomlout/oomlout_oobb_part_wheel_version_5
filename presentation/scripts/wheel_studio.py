"""OOBB wheel studio. Run through working_hero.py with Blender 5."""
import json
from math import radians, sin, cos, tau
from pathlib import Path
import sys

import bpy
from mathutils import Vector

job = json.loads(Path(sys.argv[sys.argv.index("--") + 1]).read_bytes())
root = Path(job["root"])
out = Path(job["directory"])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.preferences.filepaths.save_version = 0
scene = bpy.context.scene
scene.name = "OOBB wheels"
scene.unit_settings.system = "METRIC"
scene.unit_settings.length_unit = "MILLIMETERS"
scene.unit_settings.scale_length = .001
scene.render.engine = "CYCLES"
scene.cycles.samples = job["samples"]
scene.cycles.use_denoising = True
scene.cycles.max_bounces = 8
prefs = bpy.context.preferences.addons["cycles"].preferences
try:
    prefs.compute_device_type = "OPTIX"
    prefs.get_devices()
    for device in prefs.devices:
        device.use = device.type == "OPTIX"
    if any(d.use for d in prefs.devices):
        scene.cycles.device = "GPU"
except (TypeError, RuntimeError):
    pass
scene.render.resolution_x = job["width"]
scene.render.resolution_y = round(job["width"] * 0.56)
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.view_settings.view_transform = "AgX"
scene.view_settings.look = "AgX - Medium High Contrast"
scene.world = bpy.data.worlds.new("Soft white surround")
scene.world.use_nodes = True
scene.world.node_tree.nodes["Background"].inputs[0].default_value = (.84, .91, 1, 1)
scene.world.node_tree.nodes["Background"].inputs[1].default_value = .17


def material(name, rgb, **kwargs):
    roughness = kwargs.get("roughness", .39)
    metallic = kwargs.get("metallic", 0)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    colour = tuple(v / 3294.6 if v <= 10 else ((v / 255 + .055) / 1.055) ** 2.4 for v in rgb)
    shader = m.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*colour, 1)
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Metallic"].default_value = metallic
    m.diffuse_color = (*colour, 1)
    return m


pla = material("OOBB · satin turquoise PLA", (0, 177, 183))
rubber = material("Tyres · black elastomer", (24, 26, 29), roughness=.52)
steel = material("606 · stainless steel", (205, 211, 217), metallic=.96, roughness=.25)
shield = material("606 · dark steel shield", (89, 96, 104), metallic=.85, roughness=.34)
paper = material("Seamless · warm ivory", (239, 234, 222), roughness=.76)


def finish(obj, mat, name, parent=None, **kwargs):
    bevel = kwargs.get("bevel", 0)
    obj.name = name
    obj.data.name = name
    obj.parent = parent
    obj.data.materials.append(mat)
    if bevel:
        edge = obj.modifiers.new("Studio edge highlights", "BEVEL")
        edge.width = bevel
        edge.segments = 3
        edge.limit_method = "ANGLE"
        edge.angle_limit = radians(32)
        edge.harden_normals = True
    return obj


def group(name, position, turn=0, upright=False):
    obj = bpy.data.objects.new(name, None)
    scene.collection.objects.link(obj)
    obj.empty_display_size = 4
    obj.location = position
    obj.rotation_euler = (radians(90 if upright else 0), 0, radians(turn))
    return obj


def tyre(parent, root_d, section, label, **kwargs):
    z = kwargs.get("z", 0)
    bpy.ops.mesh.primitive_torus_add(major_radius=(root_d + section) / 2, minor_radius=section / 2,
                                   major_segments=200, minor_segments=48, location=(0, 0, z))
    bpy.ops.object.shade_smooth()
    finish(bpy.context.object, rubber, label, parent)


def bearing(parent, **kwargs):
    z = kwargs.get("z", 0)
    for name, ri, ro, depth, mat in (
        ("Inner race", 3, 4.65, 6, steel), ("Outer race", 7.22, 8.5, 6, steel),
        ("Shield", 4.68, 7.19, 5.54, shield)):
        vertices, faces = [], []
        steps = 112
        for i in range(steps):
            a = tau * i / steps
            for r, h in ((ri, -depth/2), (ro, -depth/2), (ro, depth/2), (ri, depth/2)):
                vertices.append((r*cos(a), r*sin(a), h+z))
            for j in range(4):
                b, c = 4*i, 4*((i+1) % steps)
                k = (j+1) % 4
                faces.append((b+j, c+j, c+k, b+k))
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(vertices, [], faces)
        obj = bpy.data.objects.new(name, mesh)
        scene.collection.objects.link(obj)
        finish(obj, mat, name, parent, bevel=.115)


def wheel(key, x, y, **kwargs):
    base = kwargs.get("base", 0)
    turn = kwargs.get("turn", 0)
    roll = kwargs.get("roll", 0)
    upright = kwargs.get("upright", False)
    fitted = kwargs.get("fitted", False)
    model = job["models"][key]
    d = model["details"]
    h = d["depth"]
    radius = d["outside_mm"] / 2
    root_d = d.get("groove_root_mm", d["outside_mm"] - d["groove"])
    contact = root_d / 2 + d["groove"] if fitted else radius
    centre = base + (contact if upright else h / 2)
    parent = group(key.replace("_", " ").title(), (x, y, centre), turn, upright)
    bpy.ops.wm.stl_import(filepath=str(root / model["source"]))
    obj = bpy.context.object
    obj["production_mesh"] = model["source"]
    if d["split"]:
        shift = d["outside_mm"] + 1 + d["pitch"]
        for vertex in obj.data.vertices:
            vx, vy, vz = vertex.co
            if vx > shift / 2:
                vertex.co = (vx-shift, -vy, h-vz)
    if d["roller"]:
        obj.modifiers.new("Second printed half", "MIRROR").use_axis = (False, False, True)
        bearing(parent, z=4.5)
        bearing(parent, z=-4.5)
    else:
        obj.location.z = -h / 2
    obj.rotation_euler.z = radians(roll)
    finish(obj, pla, key + " · printed body", parent, bevel=.11)
    if fitted:
        tyre(parent, root_d, d["groove"], "Round tyre " + d["oring_type"])
    if d["split"]:
        bearing(parent)
    return parent


# Left to right. Each empty carries its printable mesh and optional accessories.
wheel("8u_ring", -49, 32, upright=True, fitted=True, turn=-17, roll=10)
wheel("6u_ring", 60, 34, upright=True, fitted=True, turn=24, roll=-10)
wheel("5u_smooth", -113, -29, turn=-14)
wheel("4u_ring", -113, -29, base=6, turn=6)
wheel("3u_smooth", -113, -29, base=12, turn=18)
wheel("split", -22, -42, turn=7, fitted=True)
wheel("2u_smooth", 40, -73, turn=19)
wheel("2u_ring", 49, -24, turn=-4)
wheel("roller", 117, 5)
wheel("3u_smooth", 108, -49, turn=-16)
loose = group("Loose AS568-319", (84, -6, 2.665))
tyre(loose, 26.34, 5.33, "Unstretched O-ring")

bpy.ops.mesh.primitive_plane_add(size=4000)
finish(bpy.context.object, paper, "Ivory sweep")


def aim(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def softbox(name, xyz, length, width, power, colour):
    data = bpy.data.lights.new(name, "AREA")
    data.shape = "RECTANGLE"
    data.size, data.size_y = length, width
    data.energy = power * 1e6
    data.color = colour
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = xyz
    aim(obj, (0, 0, 22))


softbox("Key · left silk", (-215, -155, 320), 155, 141, 1.95, (1, .946, .86))
softbox("Fill · front", (189, -280, 149), 190, 130, .54, (.82, .93, 1))
softbox("Rim · rear strip", (90, 160, 233), 290, 64, 1.88, (1, .99, .95))
data = bpy.data.cameras.new("Product camera")
cam = bpy.data.objects.new("Product camera", data)
scene.collection.objects.link(cam)
cam.location = (-4, -610, 377)
aim(cam, (-4, 0, 48))
data.type = "ORTHO"
data.ortho_scale = 338
data.clip_end = 5000
scene.camera = cam
for area in bpy.context.screen.areas:
    if area.type == "VIEW_3D":
        area.spaces.active.region_3d.view_perspective = "CAMERA"
        area.spaces.active.overlay.show_overlays = False
        area.spaces.active.shading.color_type = "MATERIAL"
scene.render.filepath = "//wheels.png"
bpy.ops.wm.save_as_mainfile(filepath=str(out / "wheels.blend"), compress=True)
bpy.ops.render.render(write_still=True)
