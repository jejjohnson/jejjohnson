import sys
from pathlib import Path
from figs import S, INK, MUTED, LINE, BORDER, KNOW, STACK, BENCH, APPS, NUM, ML, MOD
CAT = ("#6d28d9", "#f5f3ff"); PAT = ("#1d4ed8", "#eff6ff"); OPS = ("#b45309", "#fffbeb"); PROD = ("#0f766e", "#f0fdfa")
CLOUD = ("#475569", "#f1f5f9"); PROP = ("#be123c", "#fff1f2")
A, B, C = "#475569", "#dc2626", "#2563eb"

def split_apply():
    f = S(1140, 580, "The GeoToolz pipeline stage by stage: search an archive, catalog it, save what you need, stream it lazily, split into overlapping patches, apply an operator per patch, combine with a window-weighted merge and write a COG or Zarr; commit and publish are proposed. Under it, the package that owns each stage, what flows between them, where storage sits, and the pipekit Sequential that the middle three form.")
    f.text(30, 42, "GeoToolz: search · catalog · save · stream · split · apply · combine · write", 22, INK, 700)
    f.text(30, 66, "xarray's split → apply → combine, with the steps a geospatial pipeline needs before and after it · dashed = proposed", 13.5, MUTED)
    st = [("Search", "STAC · CMR · GEE", "earthaccess"), ("Catalog", "index once,", "query fast"), ("Save", "stage only", "what you need"),
          ("Stream", "lazy windows", "of a Field"), ("Split", "overlapping", "patches"), ("Apply", "an operator", "per patch"),
          ("Combine", "window-weighted", "merge"), ("Write", "COG · Zarr", "georef kept"), ("Commit", "a version,", "all at once"), ("Publish", "a record the next", "search finds")]
    x0, cw = 30, 108
    cx = [x0 + i * cw + cw / 2 for i in range(10)]
    for i, (t, a, b) in enumerate(st):
        prop = i >= 8
        col = PROP[0] if prop else INK
        f.text(cx[i], 104, t, 15, col, 700, "middle")
        f.text(cx[i], 122, a, 11, MUTED, 400, "middle"); f.text(cx[i], 136, b, 11, MUTED, 400, "middle")
        if i: f.add(f'<line x1="{x0+i*cw}" y1="92" x2="{x0+i*cw}" y2="300" stroke="#e2e8f0" stroke-width="1.2"/>')
    yc = 215
    # icons
    # search: grid with hits
    for r in range(4):
        for c in range(4):
            hit = (r == 1 and c in (1, 2)) or (r == 2 and c == 1)
            f.rect(cx[0] - 34 + c * 18, yc - 36 + r * 18, 14, 14, (CAT[0] if hit else BORDER, CAT[1] if hit else "#fff"), rx=3, sw=1.1)
    f.text(cx[0], yc + 68, "AOI × dates", 10.5, MUTED, 400, "middle")
    # catalog: table
    for r in range(5):
        hit = r in (1, 3)
        f.rect(cx[1] - 40, yc - 40 + r * 16, 80, 13, (CAT[0] if hit else BORDER, CAT[1] if hit else "#fff"), rx=2, sw=1)
    f.text(cx[1], yc + 68, "query(GeoSlice)", 10.5, MUTED, 400, "middle")
    # save: cylinder
    s = cx[2]
    f.add(f'<path d="M{s-30},{yc-26} v52 a30,9 0 0 0 60,0 v-52" fill="#f8fafc" stroke="{LINE}" stroke-width="1.3"/><ellipse cx="{s}" cy="{yc-26}" rx="30" ry="9" fill="#fff" stroke="{LINE}" stroke-width="1.3"/>')
    for k in range(3): f.rect(s - 20 + k * 14, yc - 6, 10, 14, (CAT[0], CAT[1]), rx=2, sw=1)
    f.text(s, yc + 68, "stage(dest=…)", 10.5, MUTED, 400, "middle")
    # stream: scene with windows
    s = cx[3]
    f.add(f'<rect x="{s-38}" y="{yc-38}" width="76" height="76" rx="4" fill="#dcfce7" stroke="#15803d" stroke-width="1.3"/>')
    for (dx, dy, col) in [(-30, -30, A), (-12, -10, B), (2, 6, C)]:
        f.add(f'<rect x="{s+dx}" y="{yc+dy}" width="30" height="30" fill="none" stroke="{col}" stroke-width="1.6"/>')
    f.text(s, yc + 68, "field_for", 10.5, MUTED, 400, "middle")
    # split / apply / combine
    for k, col in enumerate([A, B, C]):
        yy = yc - 44 + k * 32
        f.add(f'<rect x="{cx[4]-13}" y="{yy}" width="26" height="26" rx="3" fill="#dcfce7" stroke="{col}" stroke-width="1.6"/>')
        f.add(f'<rect x="{cx[5]-17}" y="{yy-1}" width="34" height="28" rx="4" fill="#fde68a" stroke="{col}" stroke-width="1.6"/>')
        f.text(cx[5], yy + 18, "f(·)", 11.5, INK, 700, "middle")
        f.path(f"M{cx[3]+40},{yc} C{cx[3]+52},{yc} {cx[4]-28},{yy+13} {cx[4]-16},{yy+13}", col, 1.4)
        f.path(f"M{cx[4]+15},{yy+13} L{cx[5]-20},{yy+13}", col, 1.4)
        f.path(f"M{cx[5]+19},{yy+13} C{cx[5]+34},{yy+13} {cx[6]-40},{yc} {cx[6]-30},{yc}", col, 1.4)
    for k, col in enumerate([A, B, C]):
        f.add(f'<rect x="{cx[6]-26+k*10}" y="{yc-22+k*8}" width="30" height="30" rx="3" fill="#fde68a" fill-opacity="0.85" stroke="{col}" stroke-width="1.4"/>')
    f.text(cx[4], yc + 68, "SpatialPatcher", 10.5, MUTED, 400, "middle")
    f.text(cx[5], yc + 68, "NumPy or JAX", 10.5, MUTED, 400, "middle")
    f.text(cx[6], yc + 68, "OverlapAdd", 10.5, MUTED, 400, "middle")
    # write: file
    s = cx[7]
    f.add(f'<path d="M{s-26},{yc-36} h38 l14,14 v58 h-52 z" fill="#fff" stroke="{LINE}" stroke-width="1.3"/>')
    f.add(f'<rect x="{s-18}" y="{yc-16}" width="36" height="32" fill="#fde68a" stroke="{OPS[0]}" stroke-width="1.2"/>')
    f.text(s, yc + 68, "WriteCOG", 10.5, MUTED, 400, "middle")
    # commit
    s = cx[8]
    f.add(f'<line x1="{s-26}" y1="{yc}" x2="{s+18}" y2="{yc}" stroke="{PROP[0]}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    for k in range(3):
        fill = PROP[0] if k == 2 else "#fff"
        f.add(f'<circle cx="{s-26+k*22}" cy="{yc}" r="7" fill="{fill}" stroke="{PROP[0]}" stroke-width="1.4"/>')
    f.text(s + 18, yc - 14, "main", 10.5, PROP[0], 700, "middle")
    f.text(s, yc + 68, "#665", 10.5, PROP[0], 600, "middle")
    # publish
    s = cx[9]
    for r in range(3):
        hit = r == 2
        f.rect(s - 40, yc - 26 + r * 18, 80, 14, (PROP[0], PROP[1]) if hit else (BORDER, "#fff"), rx=2, sw=1, dash=hit)
    f.text(s, yc + 68, "#671", 10.5, PROP[0], 600, "middle")
    # arrows between columns (non split zone)
    for i in [0, 1, 2, 6, 7, 8]:
        a = x0 + (i + 1) * cw
        f.path(f"M{a-10},{yc} L{a+10},{yc}", PROP[0] if i >= 7 else INK, 1.6, dash=i >= 7)
    # bands
    def band(i0, i1, y, label, hue, dash=False, h=26, size=12):
        xa = x0 + i0 * cw + 4; xb = x0 + (i1 + 1) * cw - 4
        f.rect(xa, y, xb - xa, h, hue, rx=h / 2, sw=1.3, dash=dash)
        f.text((xa + xb) / 2, y + h / 2 + 4.3, label, size, hue[0], 700, "middle")
    y = 312
    band(0, 2, y, "geocatalog · GeoParquet, DuckDB", CAT)
    band(3, 3, y, "readers · Field", PROD)
    band(4, 4, y, "geopatcher", PAT); band(5, 5, y, "geoops · xrops", OPS); band(6, 6, y, "geopatcher", PAT)
    band(7, 7, y, "geoops.io", OPS); band(8, 9, y, "geocatalog, proposed", PROP, dash=True)
    y += 36
    band(4, 6, y, "pipekit: tile → predict → stitch is one Sequential", NUM)
    y += 36
    band(0, 2, y, "a GeoSlice: bounds × time × resolution × CRS", CAT, size=11.5)
    band(3, 7, y, "a GeoArray (NumPy or JAX, CRS and transform kept), or an xarray Dataset", STACK, size=11.5)
    y += 36
    band(2, 3, y, "geocloud · obstore pool", CLOUD, size=11.5); band(7, 8, y, "geocloud · COG, Zarr, Icechunk", CLOUD, size=11.5)
    y += 44
    f.text(30, y, "Rows, top to bottom: the package that owns each stage · what composes the middle three · what flows between stages · where it is stored.", 11.5, MUTED)
    f.text(30, y + 20, "Nine packages in one repository: six on GeoArray (geoarray, geoops, geopatcher, geocatalog, geocloud, geoproducts) and three on xarray (xrtoolz, xrops, xrproducts).", 11.5, MUTED)
    f.h = y + 40
    return f.svg()

PK = {"radiomax","radtrax","pyrox","kernellib","geonnax","vardax","sesmax","plumax","tracerax","filterax","pyrox-xtreme","diagnostix"}

def levels():
    f = S(1140, 880, "GeoStack along the data-maturity axis: the science axis from L0 raw instrument to L5 derived products, with methane and sea surface height running along it; the compute step between each pair of levels and the libraries that do it; and the engineering axis from compose to store, with GeoToolz on GeoArray for observations and its xarray lane for model states.")
    f.text(30, 42, "One stack along the data-maturity axis", 22, INK, 700)
    f.text(30, 66, "science says what each level means · compute is the step between two levels · engineering says how the data is stored, carried and composed", 13.5, MUTED)
    X0, CW = 180, 155
    lx = [X0 + i * CW for i in range(6)]
    OBS = ("#1d4ed8", "#eff6ff"); ST = ("#0f766e", "#f0fdfa"); DER = ("#be123c", "#fff1f2")
    hues = [OBS, OBS, OBS, ST, ST, DER]
    f.text((lx[0] + lx[2] + 140) / 2, 96, "observations", 12.5, OBS[0], 700, "middle")
    f.text((lx[3] + lx[4] + 140) / 2, 96, "model states", 12.5, ST[0], 700, "middle")
    f.text(lx[5] + 70, 96, "decisions", 12.5, DER[0], 700, "middle")
    # science
    f.rect(20, 106, 1100, 214, ("#cbd5e1", "#f8fafc"), rx=12, sw=1.2)
    f.text(34, 132, "SCIENCE", 13, INK, 700); f.text(34, 150, "what is measured", 11, MUTED); f.text(34, 164, "and modelled", 11, MUTED)
    lv = [("L0", "Unstructured", "raw instrument"), ("L1", "Structured", "calibrated radiance"), ("L2", "Retrieved", "per-pixel geophysics"),
          ("L3", "Analysis", "gridded, gap-filled"), ("L4", "Reanalysis", "model states"), ("L5", "Derived", "extremes, indicators")]
    for i, (a, b, c) in enumerate(lv):
        f.rect(lx[i], 118, 138, 62, hues[i], rx=8, sw=1.5, dash=(i == 5))
        f.text(lx[i] + 10, 136, a, 12, hues[i][0], 700); f.text(lx[i] + 10, 153, b, 14, INK, 700); f.text(lx[i] + 10, 170, c, 11, MUTED)
        if i: f.path(f"M{lx[i-1]+140},149 L{lx[i]-3},149", INK, 1.5)
    f.text(34, 212, "domains", 11.5, MUTED)
    cx = lx[0]
    for d in ["ocean", "atmosphere", "land", "ice"]:
        cx += f.chip(cx, 200, d, (LINE, "#fff"), size=11) + 6
    f.text(lx[3] - 40, 215, "one radiance stream, retrieved into every geoscience", 11.5, MUTED, italic=True)
    def chain(y, name, hue, items):
        f.text(34, y + 15, name, 12, hue[0], 700)
        pts = []
        for lvl, t in items:
            w = len(t) * 11 * 0.56 + 16
            xc = lx[lvl] + 69
            pts.append((xc, w, t))
        f.add(f'<line x1="{pts[0][0]}" y1="{y+11}" x2="{pts[-1][0]}" y2="{y+11}" stroke="{hue[0]}" stroke-opacity="0.45" stroke-width="3"/>')
        for xc, w, t in pts:
            f.chip(round(xc - w / 2, 1), y, t, hue, size=11, h=22, fill=hue[1])
    chain(240, "methane", ("#7e22ce", "#faf5ff"), [(1, "radiance"), (2, "XCH₄ enhancement"), (3, "plume mask"), (4, "flux + assimilate"), (5, "kg/h · alerts")])
    chain(278, "sea surface height", ("#0369a1", "#e0f2fe"), [(2, "along-track SSH"), (3, "gap-free map ± σ"), (4, "QG 4D-Var state")])
    # compute
    f.rect(20, 334, 1100, 160, ("#7e22ce", "#ffffff"), rx=12, sw=1.4)
    f.text(34, 360, "COMPUTE", 13, "#7e22ce", 700); f.text(34, 378, "the step between", 11, MUTED); f.text(34, 392, "two levels", 11, MUTED)
    steps = [("calibrate", "radiomax", ""), ("retrieve", "radtrax · matched filter,", "optimal estimation"), ("grid + gap-fill", "pyrox · kernellib", "geonnax · vardax OI"),
             ("model + assimilate", "sesmax · plumax · tracerax", "vardax · filterax"), ("derive", "pyrox-xtreme", "diagnostix")]
    for i, (a, b, c) in enumerate(steps):
        xc = (lx[i] + lx[i + 1] + 138) / 2
        f.rect(round(xc - 74, 1), 348, 148, 62, ("#7e22ce", "#faf5ff"), rx=8, sw=1.2)
        f.text(xc, 368, a, 13, INK, 700, "middle")
        for yy, line in ((386, b), (400, c)):
            parts = []
            for tok in line.split(" · "):
                w0, _, rest = tok.partition(" ")
                if w0 in PK:
                    parts.append(f'<tspan font-weight="700" fill="#6b21a8">{w0}</tspan>' + (f" {rest}" if rest else ""))
                else:
                    parts.append(tok)
            f.add(f'<text x="{xc}" y="{yy}" font-size="11" fill="{MUTED}" text-anchor="middle">' + " · ".join(parts) + "</text>")
    f.rect(180, 420, 920, 26, ("#b45309", "#fff7ed"), rx=13, sw=1.2)
    f.text(640, 437, "every step climbs the same ladder: simple model → trusted oracle (DA / inversion) → emulator → amortized inference", 11.5, "#b45309", 700, "middle")
    f.rect(180, 454, 920, 26, NUM, rx=13, sw=1.2)
    f.add('<text x="640" y="471" font-size="11.5" fill="#64748b" text-anchor="middle">GeoNumerics underneath: ' + " · ".join(f'<tspan font-weight="700" fill="{NUM[0]}">{n}</tspan>' for n in ["gaussx","functax","integrix","argminax","gridax","spectraldiffx","geophysix"]) + ' · on JAX, Equinox, lineax, NumPyro</text>')
    # engineering
    f.rect(20, 508, 1100, 352, ("#b45309", "#ffffff"), rx=12, sw=1.4)
    f.text(34, 536, "ENGINEERING", 13.5, "#b45309", 700); f.text(156, 536, "how it is stored, indexed, read, carried, patched, transformed and composed · GeoToolz, composed by pipekit", 11, MUTED)
    xs = lx[3] - 9
    f.add(f'<line x1="{xs}" y1="552" x2="{xs}" y2="848" stroke="{ST[0]}" stroke-width="1.4" stroke-dasharray="5 4"/>')
    rows = [("compose", [(0, 5, "pipekit · operators, graphs, assimilation cycles, training", ("#b45309", "#fffbeb"))]),
            ("transform", [(0, 2, "geoops · indices, radiometry, masks, reprojection", OBS), (3, 5, "xrops · anomalies, budgets, gradients, metrics", ST)]),
            ("patch", [(1, 5, "geopatcher · Geometry × Sampler × Window × Aggregation, either carrier", ("#1d4ed8", "#ffffff"))]),
            ("carry", [(0, 2, "geoarray · GeoArray, NumPy or JAX", OBS), (3, 5, "xarray", ST)]),
            ("read", [(0, 2, "geoproducts · GOES, Himawari, Carbon Mapper", OBS), (3, 5, "xrproducts · CMEMS, CDS, AEMET", ST)]),
            ("index", [(0, 2, "geocatalog · GeoSlice queries", OBS), (3, 5, "geocatalog.states · model-state rows", ST)]),
            ("store", [(0, 5, "geocloud · one obstore pool · COG for observations, Zarr and Icechunk for states", ("#b45309", "#fffbeb"))])]
    for k, (name, segs) in enumerate(rows):
        y = 556 + k * 42
        f.text(168, y + 20, name, 13, INK, 700, "end")
        for a, b, t, hue in segs:
            xa = lx[a] - (0 if a == 0 else 4); xb = lx[b] + 138 + (0 if b == 5 else -4)
            if b == 2: xb = xs - 6
            if a == 3: xa = xs + 6
            f.rect(round(xa, 1), y, round(xb - xa, 1), 30, hue, rx=15, sw=1.3)
            pk, _, rest = t.partition(" · ")
            from html import escape as _e
            tail = f'<tspan font-weight="400" fill="{MUTED}"> · {_e(rest)}</tspan>' if rest else ""
            f.add(f'<text x="{(xa + xb) / 2}" y="{y + 19.5}" font-size="12.5" fill="{hue[0]}" font-weight="700" text-anchor="middle">{_e(pk)}{tail}</text>')
    f.text(xs, 876, "carrier switch at L3: GeoArray (observations) → xarray (states)", 12, ST[0], 700, "middle")
    f.h = 892
    return f.svg()

if __name__ == "__main__":
    o = Path(sys.argv[1])
    (o / "split_apply.svg").write_text(split_apply())
    (o / "levels.svg").write_text(levels())
