"""Run with KLayout's strmrun. All dimensions below are in micrometres."""
from math import cos, sin, tau, hypot
from pathlib import Path

import pya as db


CAD = Path(__file__).resolve().parent
OUT = CAD / "Nanobowl_4in.gds"
DBU = 0.001
FLOW, WELL, PORT, WINDOWS, SEAT, MEMBRANE, TRIM, LABEL, WAFER = (
    1, 10, 20, 30, 31, 80, 90, 91, 99
)
ROWS = [
    ("EXP1_LINEAR", 18000, [(200, 5000), (500, 0), (1000, -5000)]),
    ("EXP2_MONOLAYER", 0, [(1000, 0)]),
    ("EXP3_SPHEROID", -18000, [(1000, 0)]),
]


def outlines(filename, name):
    """Read closed DXF outlines at their original 1 nm resolution."""
    source = db.Layout()
    options = db.LoadLayoutOptions()
    options.dxf_unit = 1000  # millimetres to micrometres
    options.dxf_dbu = DBU
    source.read(str(CAD / filename), options)
    layer = next(i for i in source.layer_indices() if source.get_info(i).name == name)
    return [list(s.dpolygon.each_point_hull()) for s in source.top_cell().shapes(layer).each()]


def guide(cell, layer, points, stroke=30):
    cell.shapes(cell.layout().layer(layer, 0)).insert(db.DPath(points + points[:1], stroke))


def circle(cell, layer, x, y, radius, count=128):
    guide(cell, layer, [db.DPoint(x + radius * cos(tau*i/count), y + radius * sin(tau*i/count))
                        for i in range(count)])


def label(cell, text, x, y, scale=1100):
    glyphs = db.TextGenerator.default_generator().text(text, DBU, scale)
    cell.shapes(cell.layout().layer(LABEL, 0)).insert(glyphs.moved(round(x/DBU), round(y/DBU)))


def build():
    layout = db.Layout()
    layout.dbu = DBU
    top = layout.create_cell("WAFER_4IN")
    circle(top, WAFER, 0, 0, 50000, 720)  # nominal wafer from 07_wafer_map
    template, = outlines("02_BC_flow.dxf", "SU8_CLEAR")
    trim, = outlines("03_BC_well_slab.dxf", "DIE_TRIM")
    windows = outlines("04_C_seat_sheet.dxf", "WINDOW_CUT")

    for name, row, channels in ROWS:
        die = layout.create_cell(name)
        guide(die, TRIM, trim)
        label(die, name.replace("_", "  "), -14500, 6400)
        for width, y in channels:
            # Move only the four taper roots. Preserve both rounded pads exactly.
            pts = [db.DPoint(p.x, y + (p.y * width/1000 if abs(p.x) == 10000 else p.y))
                   for p in template]
            die.shapes(layout.layer(FLOW, 0)).insert(db.DPolygon(pts))
            for x in (-12000, 12000):
                circle(die, PORT, x, y, 500)
            label(die, f"{width} um", 7900, y+1050, 900)
        if name in ("EXP2_MONOLAYER", "EXP3_SPHEROID"):
            circle(die, WELL, 0, 0, 3200)
            circle(die, MEMBRANE, 0, 0, 5000, 256)
        if name == "EXP3_SPHEROID":
            for window in windows:
                guide(die, WINDOWS, window)
            circle(die, SEAT, 0, 0, 300)
        for x in (-17000, 17000):
            top.insert(db.DCellInstArray(die.cell_index(), db.DTrans(db.DVector(x, row))))

    options = db.SaveLayoutOptions()
    options.gds2_write_timestamps = False
    layout.write(str(OUT), options)


def verify():
    layout = db.Layout()
    layout.read(str(OUT))
    top = layout.top_cell()
    assert layout.dbu == DBU and top.name == "WAFER_4IN"
    assert sorted((i.cell.name, i.dtrans.disp.x, i.dtrans.disp.y) for i in top.each_inst()) == sorted(
        (name, x, y) for name, y, _ in ROWS for x in (-17000, 17000))
    flow = layout.find_layer(FLOW, 0)
    assert db.Region(top.begin_shapes_rec(flow)).merged().count() == 10
    for name, row, channels in ROWS:
        die = layout.cell(name)
        mask = db.Region(die.begin_shapes_rec(flow)).merged()
        assert die.shapes(flow).size() == mask.count() == len(channels)
        ports = die.shapes(layout.find_layer(PORT, 0))
        centers = [db.DPolygon(list(s.dpath.each_point())).bbox().center() for s in ports.each()]
        assert sorted((p.x, p.y) for p in centers) == sorted(
            (x, y) for _, y in channels for x in (-12000, 12000))
        for width, y in channels:
            section = db.DBox(-10000, y-1000, 10000, y+1000).to_itype(DBU)
            expected = db.DBox(-10000, y-width/2, 10000, y+width/2).to_itype(DBU)
            assert ((mask & db.Region(section)) ^ db.Region(expected)).is_empty()
        assert hypot(17000 + 16000, abs(row) + 8000) < 50000
        print(name, "verified", channels)


if __name__ == "__main__":
    build()
    verify()
