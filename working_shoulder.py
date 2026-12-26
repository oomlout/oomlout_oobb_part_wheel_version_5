"""Generate and check the thin first layer option for the two 696 bearing lips."""
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from zipfile import ZipFile

from working_printed_pieces import digest

PROJECT = "bearing_shoulder.3mf"
REPORT = "shoulder_check.json"
SETTINGS = "Metadata/project_settings.config"


def toolpaths(gcode):
    """Measure the largest extrusion arc on each outside wall of each round body.

    The smaller of the two circles is the bore wall. Compare nozzle centreline
    radii between layers, not a nominal extrusion width or finished part size.
    """
    layers = []
    for block in gcode.split("; CHANGE_LAYER")[1:3]:
        height = float(re.search(r"; LAYER_HEIGHT: ([.0-9]+)", block)[1])
        radii = {}
        for obj in block.split("; start printing object, unique label id: ")[1:]:
            label = obj.splitlines()[0].strip()
            walls = []
            for section in obj.split("; FEATURE: Outer wall")[1:]:
                arcs = []
                for line in section.split("; WIPE_START")[0].split("; FEATURE:")[0].splitlines():
                    if line.startswith(("G2 ", "G3 ")):
                        fields = {s[0]:float(s[1:]) for s in line.split(";")[0].split()[1:] if s[0] in "IJE"}
                        if fields.get("E",0) > 0:
                            arcs.append((fields["E"], math.hypot(fields.get("I",0),fields.get("J",0))))
                if arcs:
                    walls.append(max(arcs)[1])
            if len(walls)!=2 or not 11 < max(walls) < 12.1:
                raise ValueError(f"Cannot identify the roller walls for {label}: {walls}")
            radii[label] = round(min(walls),3)
        if len(radii)!=2:
            raise ValueError("Both 696 half wheels must have circular wall paths")
        layers.append(dict(height_mm=height,bore_wall_radius_mm=radii))
    if len(layers)!=2:
        raise ValueError("Check the first two layers of the 696 plate")
    return layers


def probe(path, **kwargs):
    plate = kwargs.get("plate",1)
    exe = (kwargs.get("executable") or os.environ.get("BAMBU_STUDIO_EXE") or shutil.which("bambu-studio")
           or "C:/Program Files/Bambu Studio/bambu-studio.exe")
    with tempfile.TemporaryDirectory() as td:
        with (Path(td)/"studio.log").open("wb") as stream:
            subprocess.run([str(exe),"--slice",str(plate),"--outputdir",td,str(path.resolve())],
                           stdout=stream,stderr=subprocess.STDOUT,check=True,cwd=td)
        report = json.loads((Path(td)/"result.json").read_bytes())
        row, = report["sliced_plates"]
        if (report["return_code"] or row["id"]!=plate or row["warning_message"] or len(row["objects"])!=2
                or row["filament_change_times"] or [f["id"] for f in row["filaments"]]!=[2]):
            raise ValueError(f"Review the 696 roller profile {path}")
        data = (Path(td)/f"plate_{plate}.gcode").read_bytes()
        version = re.search(rb"Bambu\s*Studio\s+([0-9.]+)", data[:8192], re.I)
        layers = toolpaths(data.decode("utf8",errors="replace"))
        return dict(file=path.name,plate=plate,sha256=digest(path),slicer="Bambu Studio "+version[1].decode(),
                    objects=2,filament_slots=[2],gcode_bytes=len(data),warnings="",layers=layers)


def publish(folder, part, **kwargs):
    height = part["fit"]["first_layer_mm"]
    source = folder/"working.3mf"
    target = folder/PROJECT
    report = folder/REPORT
    if not 0 < height <= part["fit"]["shoulder"]:
        raise ValueError("First layer exceeds bearing shoulder height")
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        staged = Path(tmp)/PROJECT
        with ZipFile(source) as old, ZipFile(staged, "w") as revised:
            for item in old.infolist():
                data = old.read(item.filename)
                if item.filename == SETTINGS:
                    profile = json.loads(data)
                    profile["initial_layer_print_height"] = str(height)
                    data = json.dumps(profile,ensure_ascii=False).encode("utf8")
                revised.writestr(item,data)
        if kwargs.get("slice_profiles"):
            record = dict(standard=probe(source,**kwargs),recommended=probe(staged,**kwargs),
                          scope="Toolpath radii only. Check the printed shoulders before fitting the bearings.")
            if not kwargs.get("filter"):
                volume = folder.resolve().parents[1]/"output/main/working.3mf"
                record["combined"] = probe(volume,plate=7,**kwargs)
            (Path(tmp)/REPORT).write_text(json.dumps(record,indent=2)+"\n",encoding="utf8")
            (Path(tmp)/REPORT).replace(report)
        staged.replace(target)
    check(folder,part,**kwargs)


def check(folder,part,**kwargs):
    source = folder/"working.3mf"
    target = folder/PROJECT
    report = folder/REPORT
    with ZipFile(source) as a, ZipFile(target) as b:
        if a.namelist()!=b.namelist() or any(a.read(n)!=b.read(n) for n in a.namelist() if n!=SETTINGS):
            raise ValueError(f"Unexpected changes to the two roller objects in {target}")
        expected = json.loads(a.read(SETTINGS))
        expected["initial_layer_print_height"] = str(part["fit"]["first_layer_mm"])
        if expected!=json.loads(b.read(SETTINGS)):
            raise ValueError(f"Wrong settings for {target}")
    if not report.exists() and not kwargs.get("slice_profiles"):
        return
    data = json.loads(report.read_bytes())
    paths = dict(standard=source,recommended=target)
    if "combined" in data and not kwargs.get("filter"):
        paths["combined"] = folder.resolve().parents[1]/"output/main/working.3mf"
    for key,path in paths.items():
        row = data[key]
        if (row["sha256"]!=digest(path) or row["objects"]!=2 or row["warnings"] or row["plate"]!=(7 if key=="combined" else 1)
                or row["file"]!=path.name or row["filament_slots"]!=[2] or row["gcode_bytes"]<=0):
            raise ValueError(f"Rerun working_3mf.py --filter 696_bearing --slice for {path}")
        first,second = row["layers"]
        shoulder = key=="recommended"
        expected_height = part["fit"]["first_layer_mm"] if shoulder else .2
        if first["height_mm"]!=expected_height or second["height_mm"]!=.2:
            raise ValueError(f"Unexpected layer heights in {path}")
        for i,layer in enumerate((first,second)):
            values=layer["bore_wall_radius_mm"].values()
            low,high = (5.8,6.6) if shoulder and i==0 else (7.5,8.25)
            if len(values)!=2 or not all(low<radius<high for radius in values):
                raise ValueError(f"Inspect bearing lip toolpaths for {path}")
