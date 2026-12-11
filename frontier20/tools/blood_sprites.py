"""Recreate the 2.1.9 Blood Effects sprite PNGs from the original user-supplied mod."""
import argparse
import base64
from io import BytesIO
import json
from pathlib import Path
import re

from PIL import Image


STRIPS = {
    "sprGore": "sprNTTEBloodGore",
    "sprBlood": "sprNTTEBloodSplat",
    "sprBlankStreak": "sprNTTEBloodStreak",
    "sprBlankDamage": "sprNTTEBloodDamage",
}


def restore(mod: Path, project: Path) -> None:
    source = mod.read_text(encoding="utf-8-sig")
    for original, name in STRIPS.items():
        pattern = rf'global\.{original}\s*=\s*sprite_add_base64\("([A-Za-z0-9+/=]+)",\s*(\d+),\s*(\d+),\s*(\d+)\);'
        encoded, count, ox, oy = re.findall(pattern, source)[0]
        image = Image.open(BytesIO(base64.b64decode(encoded, validate=True))).convert("RGBA")
        count = int(count)
        directory = project / "sprites" / name
        path = directory / f"{name}.yy"
        params = json.loads(path.read_text(encoding="utf-8"))
        width = image.width // count
        if (image.width % count or len(params["frames"]) != count or params["width"] != width
                or params["height"] != image.height or params["sequence"]["xorigin"] != int(ox)
                or params["sequence"]["yorigin"] != int(oy)):
            raise ValueError(f"Source strips do not match {path}")
        layer = params["layers"][0]["name"]
        for index, frame in enumerate(params["frames"]):
            uid = frame["name"]
            image_part = image.crop((index * width, 0, (index + 1) * width, image.height))
            output = directory / "layers" / uid
            output.mkdir(parents=True, exist_ok=True)
            image_part.save(output / f"{layer}.png")
            image_part.save(directory / f"{uid}.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mod", type=Path)
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    restore(args.mod, args.project)
