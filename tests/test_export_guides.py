from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]


class ExportGuideTests(unittest.TestCase):
    def test_native_links(self):
        records = sorted((ROOT / "config/part_details").glob("*/working.yaml"))
        self.assertTrue(records)
        for record in records:
            ident = record.parent.name
            folder = ROOT / "parts" / ident
            with self.subTest(design=ident):
                human = (folder / "README.md").read_text(encoding="utf-8").split("<!-- workshop:end -->")[0]
                notes = (folder / "README_AI.md").read_text(encoding="utf-8").split("<!-- workshop:end -->")[0]
                self.assertIn(f"--filter {ident} --slice", notes)
                self.assertIn(f'folder = Path("parts") / "{ident}"', notes)
                for file in ("true.step", "3dpr_solidcraft.stl", "3dpr_solidcraft_measurements.json"):
                    self.assertTrue((folder / file).is_file())
                    self.assertIn(f"]({file})", notes)
                self.assertIn("](true.step)", human)
                self.assertIn("](3dpr_solidcraft.stl)", human)
                details = yaml.safe_load(record.read_bytes())["oobb_details"]
                if details.get("oring_type") and details.get("centred"):
                    self.assertIn(f'AS568-{details["oring_type"]}', human)
                    self.assertIn(f'{details["groove_root_mm"]:g} mm', human)
                if (folder / "assembly/assembly_instructions.html").exists():
                    self.assertIn(f"/parts/{ident}/assembly/assembly_instructions.html)", human)
                    self.assertIn("](https://oomlout.github.io/", human)

    def test_shoulder_project_precedes_standard_slice(self):
        import json

        report, = (ROOT / "parts").glob("*696_bearing*/shoulder_check.json")
        profile = json.loads(report.read_bytes())["recommended"]
        self.assertEqual(profile["layers"][0]["height_mm"], 0.1)
        for name in ("README.md", "README_AI.md"):
            text = (report.parent / name).read_text(encoding="utf-8").split("<!-- workshop:end -->")[0]
            self.assertLess(text.index(f']({profile["file"]})'), text.index("](working.3mf)"))
            self.assertIn("](shoulder_check.json)", text)
