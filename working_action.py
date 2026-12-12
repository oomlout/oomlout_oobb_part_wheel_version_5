"""Prepare portable native definitions and verified output paths for publication."""
from hashlib import sha256
import json
from working_oomp import records


def main(**kwargs):
    part_filter = kwargs.get("filter", "")
    modes = kwargs.get("modes", ("true", "3dpr"))
    for folder, part in records(filter=part_filter):
        for mode in modes:
            path = folder / f"{mode}_solidcraft_manifest.json"
            manifest = json.loads(path.read_bytes())
            if manifest["status"] != "success" or manifest["part_id"] != part["id"]:
                raise ValueError(f"Failed native build for {folder} ({mode})")
            # Only publish portable paths. Keep the original run logs in build/.
            manifest["manifest"] = path.as_posix()
            provenance = manifest["provenance"]
            provenance["input_path"] = (folder / "working.yaml").as_posix()
            provenance["builder"]["path"] = "working_scad.py"
            for artifact in manifest["artifacts"]:
                extension = artifact["format"]
                name = f"{mode}_solidcraft.stl" if extension == "stl" else f"{mode}.{extension}"
                artifact["path"] = (folder / name).as_posix()
            for item in manifest["published_files"]:
                file = folder / item["file"]
                if sha256(file.read_bytes()).hexdigest() != item["sha256"]:
                    raise ValueError(f"Native output differs from export manifest: {file}")
                if file.name.endswith("_definition.json"):
                    definition = json.loads(file.read_bytes())
                    definition["builder"]["path"] = "working_scad.py"
                    file.write_text(json.dumps(definition, indent=2) + "\n", encoding="utf-8")
                    item["sha256"] = sha256(file.read_bytes()).hexdigest()
            # The default export facets flatten part of the tyre groove at 13 units and up.
            details = part["oobb_details"]
            if details.get("centred") and details["groove"] and details["diameter"] >= 13:
                import working_mesh
                working_mesh.refine(folder, mode, manifest, **kwargs)
            path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
