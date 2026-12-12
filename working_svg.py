"""Generate a printable 76.2 × 50.8 mm OOMP label linking to the wheel folder."""
from html import escape
import textwrap

import qrcode

from working_oomp import records


def label(part, **kwargs):
    ink = kwargs.get("ink", "#243a3b")
    teal = kwargs.get("teal", "#007c80")
    qr = qrcode.QRCode(border=4)
    qr.add_data(part["link_github"])
    qr.make(fit=True)
    grid = qr.get_matrix()
    modules = []
    for y, row in enumerate(grid):
        for x, filled in enumerate(row):
            if filled:
                modules.append(f"M{x} {y}h1v1h-1z")
    code = "".join(modules)
    identity = part["id"]
    name = escape(part["name_proper"])
    depth = part["oobb_details"]["depth"]
    lines = textwrap.wrap(identity, width=36)
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="76.2mm" height="50.8mm" viewBox="0 0 762 508">',
           f'<title>{name}</title>', '<rect width="762" height="508" fill="white"/>',
           f'<g fill="{ink}" font-family="Arial, sans-serif">',
           f'<text x="29" y="58" font-size="33" font-weight="bold" fill="{teal}">OOBB   /   WHEEL</text>',
           f'<text x="29" y="119" font-size="36" font-weight="bold">{name}</text>',
           f'<text x="29" y="183" font-size="29">{depth:g} mm nominal depth</text>',
           f'<text x="29" y="255" font-size="44">{part["md5_6_alpha_upper"]}</text>',
           f'<path transform="translate(462 151) scale({290 / len(grid)})" fill="black" d="{code}"/>']
    for i, line in enumerate(lines):
        svg.append(f'<text x="29" y="{361+i*30}" font-family="monospace" font-size="19">{escape(line)}</text>')
    svg += ["</g>", "</svg>"]
    return "\n".join(svg) + "\n"


def main(**kwargs):
    part_filter = kwargs.get("filter", "")
    for folder, part in records(filter=part_filter):
        (folder / "label_oomp.svg").write_text(label(part, **kwargs), encoding="utf-8")


if __name__ == "__main__":
    main()
