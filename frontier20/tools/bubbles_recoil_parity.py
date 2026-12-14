"""Preserve desktop Bubble recoil while adapting other motion to mobile time."""
from pathlib import Path

SCALED_CALL = "scrFRMotionAdd(gunangle, (- 3));"
DESKTOP_CALL = "motion_add(gunangle, (- 3));"


def apply(project: Path) -> Path:
    project = Path(project)
    scripts = sorted((project / "scripts").glob("frCode_bubbles_race_*/frCode_bubbles_race_*.gml"))
    if len(scripts) != 1:
        raise FileNotFoundError(f"Expected one generated Bubbles race script, found {len(scripts)}")
    path = scripts[0]
    text = path.read_text(encoding="utf-8")
    scaled, native = text.count(SCALED_CALL), text.count(DESKTOP_CALL)
    if (scaled, native) == (1, 0):
        path.write_text(text.replace(SCALED_CALL, DESKTOP_CALL, 1), encoding="utf-8")
    elif (scaled, native) != (0, 1):
        raise ValueError(f"Unexpected Bubbles propulsion call in {path}: scaled={scaled}, native={native}")
    return path


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    print(apply(parser.parse_args().project))
