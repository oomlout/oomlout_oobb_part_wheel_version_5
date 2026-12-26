"""Wheel-specific contracts for physical print identities and bearing fits."""
from collections import Counter
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import trimesh
import yaml

from working_assembly import inventory
from working_fit import fitted, verify
from working_oomp_populate import catalogue
from working_pieces import selected, stations
from working_printed_pieces import describe
from working_3mf import print_plate
from working_shoulder import check, toolpaths


class WheelRelease(unittest.TestCase):
    def test_both_696_bearing_lips_survive_the_alternate_slice(self):
        folder, part = next(selected(filter="696_bearing"))
        check(folder, part, slice_profiles=True)
        with self.assertRaises(ValueError):
            toolpaths("; CHANGE_LAYER\n; LAYER_HEIGHT: 0.2\n")
        changed = deepcopy(part)
        changed["fit"]["first_layer_mm"] = .2
        with self.assertRaisesRegex(ValueError, "Wrong settings"):
            check(folder, changed, slice_profiles=True)

    def test_records_preserve_the_published_plate_numbers(self):
        parts = catalogue()
        plates = yaml.safe_load(Path("output/main/plates.yaml").read_bytes())
        ids = [row["part_id"] for file in plates["files"] for row in file["plates"]]
        self.assertEqual(list(parts), ids)
        self.assertEqual(len(ids),37)
        self.assertEqual(sum(p["bodies_per_stl"]*p["copies"] for p in parts.values()),44)
        self.assertEqual(len(list(selected())),8)

    def test_copy_numbers_are_per_physical_print(self):
        for folder, part in selected():
            d = part["oobb_details"]
            specs = d["printed_pieces"]
            rows = describe(folder, specs)
            self.assertEqual(rows[::-1], describe(folder, specs[::-1]))
            self.assertEqual(len(rows),part["copies"]*part["bodies_per_stl"])
            for row in rows:
                self.assertEqual(row["links"]["a"].split("/")[-1],f"{part['printed_alpha']}_{row['index']}")
                self.assertEqual(row["links"]["bip"].split("/")[-1],f"{part['printed_bip39']}_{row['index']}")
            plate = print_plate(folder, part)
            self.assertEqual(len(set(plate.source_stls)),len(rows))
            if d["roller"]:
                self.assertEqual(len(set(Path(p).read_bytes() for p in plate.source_stls)),1)
            elif d["split"]:
                self.assertEqual(len(set(Path(p).read_bytes() for p in plate.source_stls)),2)

    def test_reversed_shell_order_does_not_reassign_parts(self):
        folder, part = next(selected(filter="3_diameter_9_mm_depth_606"))
        expected = list(stations(folder, part))
        split = trimesh.Trimesh.split
        with patch.object(trimesh.Trimesh,"split",lambda mesh, **kw: split(mesh, **kw)[::-1]):
            actual = list(stations(folder, part))
        for (spec, a),(other,b) in zip(expected,actual,strict=True):
            self.assertEqual(spec,other)
            self.assertEqual(a.export(file_type="stl"),b.export(file_type="stl"))
        part["oobb_details"]["printed_pieces"][1]["centre_x_mm"] = 0
        with self.assertRaisesRegex(ValueError,"Station reuse"):
            list(stations(folder,part))

    def test_bearing_width_and_shoulder_are_measured(self):
        folder, part = next(selected(filter="696_bearing"))
        _, assets = inventory(folder, part["guide"])
        with TemporaryDirectory() as tmp:
            for field in ("bearing_width","shoulder"):
                wrong = deepcopy(part)
                wrong["fit"][field] += .5
                with self.assertRaises(ValueError):
                    verify(Path(tmp),wrong,assets)

    def test_wheel_hardware_and_directions(self):
        for folder,part in selected():
            d = part["oobb_details"]
            poses = fitted(part)
            steps = part["guide"]["steps"]
            self.assertEqual(Counter(n for s in steps for n in s["add"]), Counter(poses.keys()))
            if d["split"]:
                self.assertEqual(len(poses),11)
                self.assertEqual([poses[f"screw_{n}"][2][0] for n in range(1,5)],[0,0,180,180])
                for n in range(1,5):
                    self.assertEqual(poses[f"screw_{n}"][1][:2],poses[f"nut_{n}"][1][:2])
            if d["roller"]:
                self.assertEqual(poses["bearing_1"][1][2],-poses["bearing_2"][1][2])
                self.assertEqual(len(poses),4)


if __name__ == "__main__":
    unittest.main()
