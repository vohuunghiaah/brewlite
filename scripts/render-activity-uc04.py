"""Export the UC-04 SVG using the UC-10 activity style and one shared API exit.

Run: python scripts/render-activity-uc04.py --jar /path/to/plantuml-1.2025.4.jar
PlantUML emits one diamond per nested endif. Contract the two marked response
merges, leaving the commit/rollback merge and the UI status decision intact.
"""
import argparse
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)
SOURCE = Path(__file__).resolve().parents[1] / "docs/diagrams/2.1-Activity-UC04.puml"


def points(polygon):
    return [float(n) for n in polygon.attrib["points"].replace(" ", ",").split(",") if n]


def merge_api_exits(svg):
    group = svg.find(f"{{{SVG}}}g")
    elements = list(group)

    def following_merge(text):
        label, = [e for e in elements if (e.text or "").startswith(text)]
        return next(e for e in elements[elements.index(label) + 1:]
                    if e.tag == f"{{{SVG}}}polygon" and e.get("fill") == "#FFFFFF")

    def at(tag, **attrs):
        matches = [e for e in group.findall(f"{{{SVG}}}{tag}")
                   if all(abs(float(e.get(k)) - v) < .001 for k, v in attrs.items())]
        if len(matches) != 1:
            raise ValueError(f"Unexpected PlantUML layout at {tag} {attrs}")
        return matches[0]

    def remove_head(x, y):
        tip, = [p for p in group.findall(f"{{{SVG}}}polygon")
                if p.get("fill") == "#455963" and points(p)[2:4] == [x, y]]
        group.remove(tip)

    inner = following_merge("404 nếu thiếu sản phẩm")
    outer = following_merge("Trả 401 (JWT) hoặc 400 (DTO)")
    _, _, right, iy, _, bottom, left, _, *_ = points(inner)
    ox, top, outer_right, oy, _, outer_bottom, outer_left, _, *_ = points(outer)

    # The left and right elbows into the inner diamond are respectively the
    # write result and the missing/invalid product response.
    left_arm = at("line", x2=left, y2=iy)
    right_arm = at("line", x2=right, y2=iy)
    wx, px = float(left_arm.get("x1")), float(right_arm.get("x1"))
    write_leg = at("line", x2=wx, y2=iy)
    product_leg = at("line", x2=px, y2=iy)
    auth_arm = at("line", x2=outer_right, y2=oy)
    outgoing = at("line", x1=ox, y1=outer_bottom)
    out_bend = at("line", x1=ox, y1=float(outgoing.get("y2")))

    for x, y in [(left, iy), (right, iy), (outer_left, oy), (outer_right, oy)]:
        remove_head(x, y)
    for old in (inner, right_arm, at("line", x1=points(inner)[0], y1=bottom),
                at("line", x2=outer_left, y2=oy)):
        group.remove(old)

    # Center the shared merge under the product response. The three
    # orthogonal inputs land on distinct sides; its bottom feeds the UI.
    dx = px - ox
    radius = outer_right - ox
    def set_coords(elem, **coords):
        elem.attrib.update({k: f"{v:.4f}" for k, v in coords.items()})

    outer.set("transform", f"translate({dx:.4f} 0)")
    set_coords(write_leg, y2=oy)
    set_coords(left_arm, y1=oy, y2=oy, x2=px-radius)
    set_coords(product_leg, y2=top)
    set_coords(auth_arm, x2=px+radius)
    set_coords(outgoing, x1=px, x2=px)
    set_coords(out_bend, x1=px)

    def arrow(x, y, direction):
        ET.SubElement(group, f"{{{SVG}}}polygon", {
            "fill": "#455963", "style": "stroke:#455963;stroke-width:1;",
            "points": "-10,-4 0,0 -10,4 -6,0",
            "transform": f"translate({x:.4f} {y:.4f}) rotate({direction})",
        })
    arrow(px-radius, oy, 0)
    arrow(px, top, 90)
    arrow(px+radius, oy, 180)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jar", type=Path, required=True)
    args = parser.parse_args()
    result = subprocess.run(
        ["java", "-Dfile.encoding=UTF-8", "-jar", str(args.jar),
         "-charset", "UTF-8", "-tsvg", "-pipe"],
        input=SOURCE.read_bytes(), stdout=subprocess.PIPE, check=True)
    svg = ET.fromstring(result.stdout)
    merge_api_exits(svg)
    ET.ElementTree(svg).write(SOURCE.with_suffix(".svg"), encoding="utf-8")
