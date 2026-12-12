"""Shared project CAD contract tests; no CAD process is started."""
from contextlib import chdir
import importlib.util
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

PROJECT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(PROJECT))
import working_cad


def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class CadContractTests(unittest.TestCase):
    def test_populate_declares_type_and_output_flags(self):
        writer=Mock()
        helpers=SimpleNamespace(build_oomp_id=lambda item: '_'.join(item[f'taxonomy_{i}'] for i in range(1,8)),write_extras=writer)
        with patch.dict(sys.modules,{'oomp_populate_helper':helpers,'working_oomp_populate_extra_detail':SimpleNamespace(main=lambda **kwargs:None)}):
            populate=load('population_contract',PROJECT/'working_oomp_populate.py')
            with TemporaryDirectory() as project, chdir(project):
                populate.main()
        options=writer.call_args.args[0]
        self.assertEqual(len(options), 37)
        for option in options:
            self.assertEqual(option['oobb_details']['oobb_type'],option['oobb_type'])
            self.assertTrue(option['oobb_type'])
            for flag in ('run_scad','run_solidcraft'):
                if flag == 'run_solidcraft':
                    working_cad.solidcraft_mode(option['oobb_details'][flag])
                else:
                    self.assertIs(type(option['oobb_details'][flag]),bool)
                if flag in option:
                    self.assertEqual(option['oobb_details'][flag],option[flag])

    def test_populate_rereads_manual_parts_and_keeps_dimension_variants(self):
        from working_oomp_populate import catalogue
        with TemporaryDirectory() as project, chdir(project):
            source = Path("working_manual.yaml")
            source.write_text("options:\n- {diameter: 7, depth: 9}\n")
            first = catalogue(filter="7_diameter")
            self.assertEqual(len(first), 3)
            with source.open("a") as handle:
                handle.write("- {diameter: 7, depth: 12}\n")
            saved = source.read_bytes()
            self.assertEqual(len(catalogue(filter="7_diameter")), 4)
            self.assertEqual(source.read_bytes(), saved)

    def test_bearing_free_pairs_and_ring_stretch(self):
        from working_oomp_populate import catalogue, plain_wheel
        from working_scad import centred_grid
        wheels = catalogue(filter="plain_m6")
        self.assertEqual(len(wheels), 28)
        for units in range(2, 16):
            pair = [w["oobb_details"] for w in wheels.values() if w["oobb_details"]["diameter"] == units]
            self.assertEqual(len(pair), 2)
            smooth, grooved = sorted(pair, key=lambda d: d["groove"])
            for d in pair:
                self.assertFalse(d["bearing"] or d["roller"] or d["split"])
                self.assertEqual(d["outside_mm"], units*15-1)
                self.assertEqual(d["depth"], 6)
            self.assertEqual(smooth["groove"], 0)
            self.assertEqual(grooved["groove"], 5.33)
            self.assertRegex(grooved["oring_type"], r"^3[0-9]{2}$")
            stretch = 100*(grooved["groove_root_mm"] / grooved["ring_id_mm"] - 1)
            self.assertTrue(0 < stretch <= 5)
            self.assertEqual(round(stretch, 2), grooved["stretch_percent"])
            holes = list(centred_grid(**grooved))
            self.assertEqual(holes, list(centred_grid(**smooth)))
            positions = {(x, y): size for x, y, size in holes}
            self.assertEqual(len(positions), len(holes))
            self.assertEqual(positions[0, 0], "m6")
            for x, y, size in holes:
                self.assertEqual(positions[-y, x], size)
                self.assertEqual(positions[-x, y], size)
                self.assertEqual(size, "m6" if x % 15 == y % 15 == 0 else "m3")
                radius = 3.25 if size == "m6" else 1.8
                self.assertLessEqual((x*x+y*y)**.5 + radius + 1, grooved["groove_root_mm"]/2)
            if units == 2:
                self.assertEqual(grooved["oring_type"], "319")
                self.assertEqual(set(positions), {(x, y) for x in (-7.5, 0, 7.5) for y in (-7.5, 0, 7.5)})
                self.assertEqual(list(positions.values()).count("m3"), 8)
        with self.assertRaises(ValueError):
            plain_wheel(diameter=2, oring_type="314", ring_id=18.42)

    def test_scad_dispatches_type_instead_of_variant_and_skips_disabled(self):
        selected=Mock(side_effect=RuntimeError('selected type'))
        recipes=SimpleNamespace(get_plate=selected,get_base=Mock(),get_basic=Mock())
        oobb=SimpleNamespace(get_default_thing=lambda **kwargs:{})
        with patch.dict(sys.modules,{'oobb':oobb,'working_scad':recipes}):
            scad=load('scad_contract',PROJECT/'scad_help.py')
        part={'oobb_name':'basic','oobb_details':{'oobb_type':'plate'},'kwargs':{'oobb_type':'plate','run_scad':True,'run_solidcraft':True,'depth':3}}
        with self.assertRaisesRegex(RuntimeError,'selected type'):
            scad.make_scad_generic(part)
        self.assertEqual(selected.call_count,1)
        self.assertNotIn('oobb_type',selected.call_args.kwargs)
        self.assertNotIn('run_scad',selected.call_args.kwargs)
        recipes.get_basic.assert_not_called()
        recipes.get_base.assert_not_called()
        part['oobb_details']['run_scad']=False
        scad.make_scad_generic(part)
        self.assertEqual(selected.call_count,1)

    def test_new_type_needs_only_matching_backend_function(self):
        part={'oobb_name':'basic','oobb_details':{'oobb_type':'bracket'}}
        native=SimpleNamespace(get_bracket=lambda:'native bracket')
        scad=SimpleNamespace(get_bracket=lambda:'scad bracket')
        self.assertEqual(working_cad.resolve_builder(native,part)(),'native bracket')
        self.assertEqual(working_cad.resolve_builder(scad,part)(),'scad bracket')
        with self.assertRaisesRegex(ValueError,'get_bracket'):
            working_cad.resolve_builder(SimpleNamespace(get_base=lambda:None),part,legacy_fallback=True)

    def test_scad_and_native_receive_the_same_features(self):
        import working_scad
        from working_oomp_populate import catalogue
        def append(thing, **kwargs):
            thing["requests"].append(kwargs)
        with patch.dict(sys.modules, {"oobb": SimpleNamespace(append_full=append)}):
            for part in catalogue().values():
                details = part["oobb_details"]
                for mode in ("3dpr", "true"):
                    a, b = {"scad": []}, {"requests": []}
                    working_scad.get_wheel(a, mode=mode, **details)
                    working_scad.get_wheel(b, mode=mode, **details)
                    self.assertEqual(a["scad"], b["requests"])
                    shapes = [feature["shape"] for feature in a["scad"]]
                    self.assertEqual(shapes.count("oring"), part["bodies_per_stl"] if details["groove"] else 0)
                    if details["roller"]:
                        self.assertNotIn("oring", shapes)
                    if details["split"]:
                        self.assertEqual(shapes.count("polyg"), 4)
                        self.assertEqual(shapes.count("cube"), 8 if mode == "3dpr" else 0)
