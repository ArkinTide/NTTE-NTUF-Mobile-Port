"""Regression for preserving PC Bubbles recoil in the mobile GML stage."""
from pathlib import Path
from tempfile import TemporaryDirectory
import importlib.util
import sys

MODULE = Path(__file__).with_name("bubbles_recoil_parity.py")
spec = importlib.util.spec_from_file_location("bubbles_recoil_parity", MODULE)
parity = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = parity
spec.loader.exec_module(parity)

with TemporaryDirectory() as temporary:
    project = Path(temporary)
    script = project / "scripts/frCode_bubbles_race_test/frCode_bubbles_race_test.gml"
    script.parent.mkdir(parents=True)
    script.write_text(
        "scrFRMotionAdd(gunangle, (- 3));\n"
        "scrFRMotionAdd(direction, 2);\n",
        encoding="utf-8",
    )
    assert parity.apply(project) == script
    patched = script.read_text(encoding="utf-8")
    assert patched == "motion_add(gunangle, (- 3));\nscrFRMotionAdd(direction, 2);\n"
    assert parity.apply(project) == script
    assert script.read_text(encoding="utf-8") == patched

print("PASS: Bubbles keeps the authored -3 impulse; other scaled movement calls stay wrapped.")
