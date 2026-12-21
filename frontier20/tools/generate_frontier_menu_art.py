"""Rebuild Storms' native loadout frames from the original NTUF crown icon.

The textual .yy resource is maintained in native/menu-assets. PNGs are derived
from upstream original/Frontier/Sprites/Crowns/sprCrownStormsIcon.png; no encoded
artwork is embedded here. Requires Pillow, as does the main asset importer.
Run --check to verify the current binary files without writing them.
"""
from pathlib import Path
import argparse
import hashlib
from io import BytesIO
import json

ROOT = Path(__file__).resolve().parents[1]
RESOURCE = 'sprFRStormsLoadout'
SOURCE = ROOT / 'original/Frontier/Sprites/Crowns/sprCrownStormsIcon.png'
LOCKED_SHAPE = ROOT / 'original/Frontier/Sprites/Crowns/sprCrownStormsIdle.png'
TEMPLATE = ROOT / 'native/menu-assets' / RESOURCE


def remove_storms_card(icon):
    """Only the two purple swatches in the upstream loadout card are matte."""
    digest = hashlib.sha256(icon.tobytes()).hexdigest()
    if icon.size != (24, 32) or digest != '9f128bcc0f637340676aa20ad88be7a087490686e43b47e5b4091f751ee227b4':
        raise ValueError('Storms artwork changed. Review the card palette before regenerating.')
    card = {(62, 44, 80, 255), (42, 29, 55, 255)}
    result = icon.copy()
    for y in range(icon.height):
        for x in range(icon.width):
            if icon.getpixel((x, y)) in card:
                result.putpixel((x, y), (0, 0, 0, 0))
    return result


def generate(source=SOURCE, output=TEMPLATE, check=False):
    from PIL import Image

    source, output = Path(source), Path(output)
    metadata = json.loads((TEMPLATE / (RESOURCE + '.yy')).read_text('utf8'))
    with Image.open(source) as upstream:
        icon = upstream.convert('RGBA')
    assert icon.size == (24, 32), 'Upstream Storms crown icon dimensions changed'
    unlocked = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    unlocked.paste(remove_storms_card(icon), (4, 0))
    # Keep the locked silhouette derived from Idle independently of the card.
    with Image.open(LOCKED_SHAPE) as source_shape:
        shape = source_shape.convert('RGBA')
    assert shape.size == (16, 16), 'Upstream transparent Storms crown changed'
    alpha = shape.getchannel('A').resize((32, 32), Image.Resampling.NEAREST)
    assert 0 < sum(value != 0 for value in alpha.getdata()) < 32 * 32
    assert all(alpha.getpixel(point) == 0 for point in ((0, 0), (31, 0), (0, 31), (31, 31)))
    shade = Image.new('L', unlocked.size, 66) # Match sprLockedLoadoutCrown exactly
    locked = Image.merge('RGBA', (shade, shade, shade, alpha))
    layer = metadata['layers'][0]['name']
    files = {}
    for frame, image in zip(metadata['frames'], (unlocked, locked), strict=True):
        buffer = BytesIO()
        image.save(buffer, format='PNG')
        encoded = buffer.getvalue()
        for relative in (Path(frame['name'] + '.png'),
                         Path('layers') / frame['name'] / (layer + '.png')):
            target = output / relative
            if check:
                assert target.read_bytes() == encoded, 'Derived crown artwork differs: ' + str(target)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(encoded)
            files[relative.as_posix()] = hashlib.sha256(encoded).hexdigest()
    return {'resource': RESOURCE, 'source': str(source),
            'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
            'frame_size': [32, 32], 'origin': [16, 16],
            'locked_shape': str(LOCKED_SHAPE),
            'locked_shape_sha256': hashlib.sha256(LOCKED_SHAPE.read_bytes()).hexdigest(),
            'derivation': 'unlocked upstream icon minus both purple card colors, padded x+4; locked transparent upstream Idle nearest2x alpha, native RGB66 silhouette',
            'check_only': check, 'files_sha256': files}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=SOURCE)
    parser.add_argument('--output', type=Path, default=TEMPLATE)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    print(json.dumps(generate(args.source, args.output, args.check), indent=2))
