"""Check real wheel sections and OOMP hardware against the authored placements."""
import json

import numpy as np
import trimesh

from working_printed_pieces import digest


def hardware_mesh(path):
    model = trimesh.load_scene(path).to_geometry()
    model.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2, [1,0,0]))
    model.apply_scale(1000)
    return model


def fitted(part):
    d = part["oobb_details"]
    fit = part["fit"]
    shoulder = fit["shoulder"]
    half = d["depth"]/2
    straight, flip, origin = [0,0,0], [180,0,0], [0,0,0]
    if d["roller"]:
        return dict(lower=("lower", origin, flip), upper=("upper", origin, straight),
                    bearing_1=("bearing", [0,0,shoulder], straight),
                    bearing_2=("bearing", [0,0,-shoulder], flip))
    if not d["split"]:
        return dict(body=("body", origin, straight), bearing=("bearing", [0,0,shoulder], straight))
    poses = dict(lower=("lower", [0,0,-half], straight), upper=("upper", [0,0,half], flip),
                 bearing=("bearing", [0,0,-fit["bearing_width"]/2], straight))
    p = d["pitch"]
    for n, (x,y,sign) in enumerate(((p,p/2,1),(-p,-p/2,1),(p/2,-p,-1),(-p/2,p,-1)), 1):
        tip = sign*(half-fit["head_recess"]-fit["screw_length"])
        nut = -sign*(half-fit["nut_depth"]+fit["nut_thickness"])
        poses[f"screw_{n}"] = ("screw", [x,y,tip], straight if sign == 1 else flip)
        poses[f"nut_{n}"] = ("nut", [x,y,nut], [0,0,30] if sign == 1 else flip)
    return poses


def check_seat(mesh, fit, tol):
    z = mesh.vertices[:,2]
    r = np.linalg.norm(mesh.vertices[:,:2], axis=1)
    for key, level in (("opening_diameter", 0), ("opening_diameter", fit["shoulder"]),
                       ("seat_diameter", fit["shoulder"])):
        layer = r[np.abs(z-level) < .001]
        if len(layer) < 6 or np.count_nonzero(np.abs(2*layer-fit[key]) < tol) < 6:
            raise ValueError(f"Check {key} at Z={level}")
    if fit["opening_diameter"] >= fit["bearing_od"] or fit["seat_diameter"] <= fit["bearing_od"]:
        raise ValueError("Check bearing support and entry clearance")


def check_sockets(mesh, sign, poses, fit, half, tol):
    vertices = mesh.vertices
    for i in range(1,5):
        x,y,_ = poses[f"screw_{i}"][1]
        r = np.linalg.norm(vertices[:,:2]-[x,y],axis=1)
        outer = half-sign*vertices[:,2]
        face = r[(r<4)&(np.abs(outer)<.001)]
        # The nearby tyre groove reaches within 2.73 mm of a joint on the 44 mm rim.
        bore = r[(r<2.5)&(np.abs(outer-half)<.001)]
        head = (i<=2) == (sign==1)
        radius = fit["countersink_radius"] if head else fit["nut_corner_radius"]
        depth = fit["countersink_depth"] if head else fit["nut_depth"]
        if (len(face)<6 or not np.allclose(face,radius,atol=tol)
                or len(bore)<6 or not np.allclose(bore,fit["printed_bore"]/2,atol=tol)
                or not np.any((r<4)&(np.abs(outer-depth)<.001))):
            raise ValueError(f"Check screw station {i} on face {sign}")


def verify(folder, part, assets, **kwargs):
    tol = kwargs.get("tolerance", .016)
    fit = part["fit"]
    d = part["oobb_details"]
    poses = fitted(part)
    originals = {}
    prints = []
    for key,(path,_) in assets.items():
        if path.suffix == ".glb":
            originals[key] = hardware_mesh(path)
        else:
            originals[key] = trimesh.load_mesh(path)
            check_seat(originals[key],fit,tol)
            prints.append(key)
    bearing = originals["bearing"]
    if (not np.allclose(bearing.extents, [fit["bearing_od"], fit["bearing_od"], fit["bearing_width"]], atol=tol)
            or abs(np.linalg.norm(bearing.vertices[:,:2],axis=1).min()*2-fit["bearing_id"])>tol):
        raise ValueError("Check bearing dimensions")
    if d["split"]:
        if (not np.allclose(originals["screw"].extents, [2*fit["head_radius"]]*2+[fit["screw_length"]], atol=tol)
                or not np.allclose(originals["nut"].extents[1:], [fit["nut_across_flats"],fit["nut_thickness"]],atol=tol)):
            raise ValueError("Check hardware geometry")
    meshes = {}
    for key,(role,pos,rotation) in poses.items():
        mesh = originals[role].copy()
        mesh.apply_transform(trimesh.transformations.euler_matrix(*np.radians(rotation)))
        mesh.apply_translation(pos)
        if not mesh.is_volume:
            raise ValueError(f"Open solid {key}")
        meshes[key] = mesh
    result = dict(status="PASS",source_sha256={k:digest(v[0]) for k,v in assets.items()},
                  shoulder_mm=fit["shoulder"],diametral_clearance_mm=round(fit["seat_diameter"]-fit["bearing_od"],3),
                  scope="CAD only. Test bearing retention, rotation and printed tolerances on the actual assembly.")
    half = d["depth"]/2
    if d["split"]:
        for key,sign in (("lower",-1),("upper",1)):
            check_sockets(meshes[key],sign,poses,fit,half,tol)
        if abs(2*fit["shoulder"]+fit["bearing_width"]-2*half)>tol:
            raise ValueError("Wheel halves do not meet at the bearing")
        projection = fit["screw_length"]+fit["head_recess"]-2*half
        engagement = projection+fit["nut_depth"]-fit["nut_thickness"]
        if engagement<.5 or projection>2:
            raise ValueError("Check screw projection")
        result.update(stations=4,tip_past_nut_mm=round(engagement,3),tip_past_rim_mm=round(projection,3))
    if d["roller"]:
        result["bearing_exposure_mm"] = round(max(0,meshes["bearing_1"].bounds[1,2]-meshes["upper"].bounds[1,2]),3)
    collisions = {}
    for family in part["guide"]["hardware"]:
        group = trimesh.util.concatenate([meshes[key] for key,v in poses.items() if v[0]==family])
        for key in prints:
            overlap = trimesh.boolean.intersection([meshes[key],group],engine="manifold")
            # Touching faces can leave zero-volume triangles at the shoulder.
            triangles = overlap.triangles
            signed = np.einsum("ij,ij->i", triangles[:,0], np.cross(triangles[:,1],triangles[:,2]))
            collisions[key+"_"+family] = abs(float(signed.sum()/6))
    if max(collisions.values())>.0001:
        raise ValueError(f"Check wheel interference in {folder.name}: {collisions}")
    result["overlap_mm3"] = collisions
    (folder/"fit_checks.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf8")
    return result
