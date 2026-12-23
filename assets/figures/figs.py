"""Profile figures: the loop, one method's trip and the GeoStack layer grid."""
import sys
from pathlib import Path
from html import escape as e

FONT = "Inter, 'Helvetica Neue', Arial, 'DejaVu Sans', sans-serif"
INK, MUTED, LINE, BORDER, PANEL = "#1e293b", "#64748b", "#94a3b8", "#cbd5e1", "#f8fafc"
KNOW = ("#6d28d9", "#f5f3ff"); STACK = ("#1d4ed8", "#eff6ff")
BENCH = ("#b45309", "#fff7ed"); APPS = ("#be123c", "#fff1f2")
NUM = ("#475569", "#f1f5f9"); ML = ("#7e22ce", "#faf5ff"); MOD = ("#0f766e", "#f0fdfa")

class S:
    def __init__(s, w, h, desc):
        s.w, s.h, s.p = w, h, []
        s.desc = desc
    def add(s, x): s.p.append(x)
    def rect(s, x, y, w, h, hue=(BORDER, "#fff"), rx=10, sw=1.4, dash=False):
        d = ' stroke-dasharray="5 4"' if dash else ""
        # main boxes (not chips, not dashed) get a soft shadow so they lift off the card
        sh = ' filter="url(#sh)"' if (not dash and h >= 40 and w >= 60) else ""
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{hue[1]}" stroke="{hue[0]}" stroke-opacity="0.85" stroke-width="{sw}"{d}{sh}/>')
    def text(s, x, y, t, size=13, color=INK, weight=400, anchor="start", italic=False):
        st = ' font-style="italic"' if italic else ""
        if size >= 20: st += ' letter-spacing="-0.3"'
        elif t.isalpha() and t.isupper() and len(t) > 3: st += ' letter-spacing="1.2"'
        s.add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}"{st}>{e(t)}</text>')
    def chip(s, x, y, t, hue=(BORDER, "#fff"), size=11.5, h=22, dash=False, fill=None):
        w = len(t) * size * 0.56 + 16
        hh = (hue[0], fill or "#ffffff")
        s.rect(x, y, round(w, 1), h, hh, rx=h / 2, sw=1.2, dash=dash)
        s.text(round(x + w / 2, 1), y + h / 2 + size * 0.36, t, size=size, color=hue[0], weight=600, anchor="middle")
        return w
    def path(s, d, color=LINE, sw=1.6, dash=False, arrow=True):
        dd = ' stroke-dasharray="6 5"' if dash else ""
        m = f' marker-end="url(#a{color[1:]})"' if arrow else ""
        s.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}"{dd}{m}/>')
    def svg(s):
        cols = {c for c in "".join(s.p).split('url(#a')[1:] for c in [c[:6]]}
        marks = "".join(f'<marker id="a{c}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse"><path d="M0,0.8 L10,5 L0,9.2 L2.2,5 z" fill="#{c}"/></marker>' for c in sorted(cols))
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}" width="{s.w}" height="{s.h}" font-family="{FONT}" role="img" text-rendering="geometricPrecision" aria-label="{e(s.desc)}"><defs>{marks}<filter id="sh" x="-5%" y="-5%" width="110%" height="120%"><feDropShadow dx="0" dy="1.5" stdDeviation="2" flood-color="#0f172a" flood-opacity="0.07"/></filter></defs>'
                f'<rect x="0.5" y="0.5" width="{s.w-1}" height="{s.h-1}" rx="16" fill="#ffffff" stroke="#e2e8f0"/>' + "".join(s.p) + "</svg>")

def node(f, x, y, w, h, hue, title, sub, lines, chips_):
    f.rect(x, y, w, h, hue, rx=14, sw=2)
    f.text(x + 20, y + 34, title, 22, hue[0], 700)
    f.text(x + 20, y + 56, sub, 13.5, INK, 600)
    yy = y + 80
    for ln in lines:
        f.text(x + 20, yy, ln, 12.5, MUTED); yy += 18
    cx = x + 20; cy = y + h - 36
    for c in chips_:
        w2 = len(c) * 11 * 0.58 + 18
        if cx + w2 > x + w - 14: cx = x + 20; cy += 0
        cx += f.chip(cx, cy, c, hue, size=11) + 6

# ---------------------------------------------------------------- 1. the loop
def loop():
    f = S(1140, 600, "The loop: GeoKnowledge says what a method is and why it works; GeoStack is the code; GeoBench runs the code against a known truth and only what passes is written back as evidence; failures come back as gaps for research. Five uses read the knowledge base, through the Lexicon.")
    f.text(30, 42, "Write it down, build it, prove it", 22, INK, 700)
    f.text(30, 66, "three repositories, one loop · a method is written down, coded, tested on a known truth, and only then claimed", 13.5, MUTED)
    W, H, Y = 300, 200, 150
    xs = [30, 420, 810]
    node(f, xs[0], Y, W, H, KNOW, "GeoKnowledge", "what a method is, and why it works",
         ["253 methods · 576 nouns · 260 symbols", "a grammar of geoscience questions in YAML", "lenses, courses and house notation"],
         ["methods", "notation", "courses"])
    node(f, xs[1], Y, W, H, STACK, "GeoStack", "how it is done, in JAX",
         ["two dozen libraries, four layers", "imports only point down", "pure function → Operator → pipeline"],
         ["GeoNumerics", "GeoML", "GeoModels"])
    node(f, xs[2], Y, W, H, BENCH, "GeoBench", "does it actually work?",
         ["worlds with a known truth", "simulated instruments, scored runs", "admission and regression"],
         ["known truth", "scores", "gate"])
    # forward arrows
    for i, lab in [(0, "spec + code sketch"), (1, "code to run")]:
        x0 = xs[i] + W + 4; x1 = xs[i + 1] - 6; ym = Y + 70
        f.path(f"M{x0},{ym} L{x1},{ym}", INK, 2)
        a, b = lab.split(" ", 1) if " " in lab else (lab, "")
        f.text((x0 + x1) / 2, ym - 26, lab.split(" + ")[0] if "+" in lab else "code", 12, INK, 600, "middle")
        f.text((x0 + x1) / 2, ym - 10, "+ code sketch" if "+" in lab else "to run", 12, INK, 600, "middle")
    f.path(f"M{xs[2]-6},{Y+120} L{xs[1]+W+4},{Y+120}", LINE, 1.6, dash=True)
    f.text((xs[1] + W + xs[2]) / 2, Y + 138, "fails", 12, MUTED, 600, "middle")
    f.text((xs[1] + W + xs[2]) / 2, Y + 154, "→ a gap", 12, MUTED, 400, "middle")
    # top arc: passes -> evidence
    xa, xb = xs[2] + W / 2, xs[0] + W / 2
    f.path(f"M{xa},{Y-4} C{xa},{Y-62} {xb},{Y-62} {xb},{Y-6}", BENCH[0], 2.2)
    f.chip(440, Y - 60, "passes → written back as evidence: status run, then verified", BENCH, size=12, h=24, fill="#fff7ed")
    # who reads it
    ay = 420
    f.rect(30, ay, 1080, 150, KNOW, rx=14, sw=2)
    f.text(50, ay + 34, "Who reads it", 22, KNOW[0], 700)
    f.text(50, ay + 56, "five uses; only research writes, and only through the bench", 13.5, INK, 600)
    cx = 50
    for c in ["my library", "research", "consulting", "teaching", "agents"]:
        cx += f.chip(cx, ay + 72, c, KNOW, size=12, h=26, fill="#ffffff" if c != "research" else "#f5f3ff") + 8
    f.text(50, ay + 124, "a question none of them can answer becomes a gap for research", 12.5, MUTED)
    f.rect(560, ay + 18, 530, 114, (KNOW[0], "#ffffff"), rx=10, sw=1.4)
    f.text(580, ay + 46, "The Lexicon", 17, KNOW[0], 700)
    f.text(580, ay + 68, "the whole knowledge base as one searchable page:", 12.5, INK)
    f.text(580, ay + 86, "2189 entries · 253 methods · 164 worked problems", 12.5, INK, 600)
    f.text(580, ay + 104, "each method with what its name hides, its maths, its code", 12.5, MUTED)
    f.text(580, ay + 122, "and the evidence on what it costs", 12.5, MUTED)
    f.path(f"M{xs[0]+W/2},{ay-6} L{xs[0]+W/2},{Y+H+4}", KNOW[0], 1.8)
    f.text(xs[0] + W / 2 + 10, Y + H + 32, "read by", 12, KNOW[0], 600)
    f.path(f"M{xs[2]+W/2},{ay-6} L{xs[2]+W/2},{Y+H+4}", LINE, 1.6, dash=True)
    f.text(xs[2] + W / 2 + 10, Y + H + 32, "research proposes", 12, MUTED, 600)
    f.text(xs[2] + W / 2 + 10, Y + H + 48, "to the bench", 12, MUTED)
    return f.svg()

# ---------------------------------------------------------------- 2. the trip
def trip():
    f = S(1140, 360, "One method's trip through the three repositories. Methane flux by integrated mass enhancement has made the whole trip; the Kalman update for sea surface height is halfway.")
    f.text(30, 42, "One method's trip", 22, INK, 700)
    f.text(30, 66, "solid = built · dashed = not yet", 13.5, MUTED)
    cols = [(KNOW, "1 · written down", "GeoKnowledge"), (STACK, "2 · coded", "GeoStack"),
            (BENCH, "3 · proved", "GeoBench"), (KNOW, "4 · linked back", "GeoKnowledge")]
    x0, cw, gap = 190, 222, 8
    for i, (hue, a, b) in enumerate(cols):
        x = x0 + i * (cw + gap)
        f.text(x + 4, 100, a, 13, hue[0], 700); f.text(x + 4, 118, b, 12, MUTED)
    rows = [
        ("Methane", "emission rate, kg/h", [
            (0, ["ime_flux", "Q = U_eff · IME / L", "what it hides: steady wind,", "a mask that catches the plume"]),
            (0, ["plumax.ime_flux", "radtrax matched filter before it", "pure function + pipekit", "Operator"]),
            (0, ["permian_point_source_v1", "500 kg/h at 3 m/s, 50-channel", "simulated spectrometer:", "18 % low, inside 25 % tolerance"]),
            (0, ["status: run", "the entry names the copied", "metrics file and the GeoBench", "commit it came from"])]),
        ("Sea surface", "height, gap-free map", [
            (0, ["kalman_update", "G = P Hᵀ (H P Hᵀ + σ² I)⁻¹", "written in TeX, NumPy,", "JAX and Rust"]),
            (0, ["gaussx_infer", "kalman_gain · etkf_analysis", "link checked by eye", "(status: read)"]),
            (1, ["not run yet", "its sibling, optimal interp.,", "runs on gulf_stream_like", "_field_v1"]),
            (1, ["no verified status yet", "the strongest claim a link", "can make today is read", ""])]),
    ]
    y = 134
    for name, sub, cells in rows:
        f.text(30, y + 44, name, 16, INK, 700); f.text(30, y + 64, sub, 12, MUTED)
        for i, (dash, ls) in enumerate(cells):
            hue = cols[i][0]; x = x0 + i * (cw + gap)
            f.rect(x, y, cw, 98, (hue[0] if not dash else LINE, hue[1] if not dash else "#ffffff"), rx=10, sw=1.6, dash=bool(dash))
            f.text(x + 12, y + 24, ls[0], 13, hue[0] if not dash else MUTED, 700)
            for k, l in enumerate(ls[1:]):
                f.text(x + 12, y + 44 + 17 * k, l, 11.5, INK if not dash else MUTED)
            if i < 3 and not cells[i + 1][0]:
                f.path(f"M{x+cw-2},{y+49} L{x+cw+gap+2},{y+49}", INK, 1.6)
        y += 112
    return f.svg()

# ---------------------------------------------------------------- 3. timeline
def timeline():
    f = S(1140, 560, "Timeline 2017 to 2026 with a broken axis: nine years of research code on the left, then 2026 month by month on the right, when the stack, the bench, the knowledge base and the apps arrived.")
    f.text(30, 42, "A decade of research code, then one year that tied it together", 22, INK, 700)
    f.text(30, 66, "first commit of each repository, by the lane it grew into · left: 2017–2025 by year · right: 2026 by month", 13.5, MUTED)
    L0, L1 = 190, 590           # years 2017..2026 (start)
    R0, R1 = 630, 1110          # 2026 Jan..Dec end
    def xy(yr): return L0 + (yr - 2017) / 9 * (L1 - L0)
    def xm(m): return R0 + (m - 1) / 12 * (R1 - R0)
    # era bands
    eras = [(L0 - 8, L1 + 8, "research code, paper by paper", "#f8fafc"), (R0 - 8, xm(10), "one stack", "#eef2ff"), (xm(10), R1, "one system", "#fdf4ff")]
    for a, b, lab, c in eras:
        f.add(f'<rect x="{a:.1f}" y="84" width="{b-a:.1f}" height="420" fill="{c}"/>')
        f.text((a + b) / 2, 100, lab, 12, MUTED, 700, "middle")
    lanes = [("Knowledge", "notes → knowledge base", KNOW), ("GeoML", "learning + inference", ML),
             ("GeoModels", "+ GeoNumerics", MOD), ("GeoStack core", "data + composition", STACK),
             ("Bench", "data + evaluation", BENCH), ("Apps", "people + decisions", APPS)]
    ly = {}
    for i, (n, s_, hue) in enumerate(lanes):
        y = 112 + i * 64
        ly[n] = y
        f.add(f'<rect x="30" y="{y}" width="1080" height="56" rx="10" fill="{hue[1]}" fill-opacity="0.75" stroke="{hue[0]}" stroke-width="1.2"/>')
        f.text(44, y + 25, n, 13.5, hue[0], 700); f.text(44, y + 42, s_, 11.5, MUTED)
    # break marks
    f.add(f'<path d="M{L1+14},108 l8,-6 M{L1+22},108 l8,-6 M{L1+14},504 l8,-6 M{L1+22},504 l8,-6" stroke="{LINE}" stroke-width="1.6"/>')
    def ev(lane, x, label, row=0, hue=None, dash=False):
        hue = hue or dict((n, h) for n, _, h in lanes)[lane]
        w = len(label) * 11 * 0.58 + 18
        x = min(max(x - w / 2, 150), 1104 - w)
        f.chip(round(x, 1), ly[lane] + 4 + row * 25, label, hue, size=11, h=21, dash=dash)
    ev("Knowledge", xy(2020.75), "research_notebook")
    ev("Knowledge", xm(12.35), "GeoKnowledge", 1)
    ev("GeoML", xy(2017.1), "manipy"); ev("GeoML", xy(2018.1), "kernellib", 1); ev("GeoML", xy(2019.1), "rbig")
    ev("GeoML", xy(2022.4), "ml4ssh", 1); ev("GeoML", xy(2023.6), "jbayesevt")
    ev("GeoML", xm(3), "vardax · gauss_flows"); ev("GeoML", xm(4.5), "pyrox · filterax", 1); ev("GeoML", xm(6), "geonnax")
    ev("GeoModels", xy(2023.3), "finitevolX · spectraldiffx · somax")
    ev("GeoModels", xy(2025.3), "plumax · methane", 1)
    ev("GeoModels", xm(3.9), "gaussx", 1)
    ev("GeoModels", xm(10.9), "radtrax · sesmax")
    ev("GeoModels", xm(11.4), "functax · argminax · integrix · +4", 1)
    ev("GeoStack core", xm(5.4), "GeoToolz · pipekit")
    ev("GeoStack core", xm(10.4), "GeoStack", 1)
    ev("Bench", xy(2023.2), "OceanBench · NeurIPS 2023")
    ev("Bench", xm(12.25), "GeoBench", 1)
    ev("Apps", xm(10.2), "geoapps")
    # renames
    # axis
    for yr in range(2017, 2026):
        f.text(xy(yr), 524, str(yr)[2:] if yr > 2017 else "2017", 12, MUTED, 600, "middle")
    for m, lab in zip(range(1, 13), "J F M A M J J A S O N D".split()):
        f.text(xm(m) + (R1 - R0) / 24, 524, lab, 12, MUTED, 600, "middle")
    f.text((R0 + R1) / 2, 546, "2026", 13, INK, 700, "middle")
    f.text((L0 + L1) / 2, 546, "2017 – 2025", 13, INK, 700, "middle")
    return f.svg()

# ---------------------------------------------------------------- 4. library grid
def grid():
    f = S(1140, 410, "GeoStack's libraries, about two dozen, in four layers. GeoModels on top, then GeoML, then GeoNumerics, with the GeoStack core for data and composition beside them; imports only point down.")
    f.text(30, 42, "GeoStack: four layers of small libraries, imports only point down", 22, INK, 700)
    f.text(30, 66, "each library owns one concept; a method is written once, in the lowest layer that may hold it", 13.5, MUTED)
    layers = [
        ("GeoModels", "differentiable physics", MOD, [("radtrax", "radiative transfer"), ("plumax", "plumes, flux"), ("sesmax", "Earth-system models")]),
        ("GeoML", "learning + inference", ML, [("vardax", "variational DA"), ("filterax", "ensemble filters"), ("pyrox", "GPs, BNNs, extremes"), ("kernellib", "kernels"), ("geonnax", "neural fields"), ("gauss_flows", "normalizing flows"), ("rbig", "Gaussianization"), ("manipy", "manifolds")]),
        ("GeoNumerics", "the maths underneath", NUM, [("gaussx", "structured lin. alg."), ("functax", "function approx."), ("integrix", "integration"), ("argminax", "optimisation + UQ"), ("gridax", "finite volumes"), ("spectraldiffx", "spectral"), ("geophysix", "physical facts"), ("radiomax", "radiometry"), ("diagnostix", "diagnostics"), ("tracerax", "particles")]),
    ]
    y = 90
    for name, sub, hue, libs in layers:
        bh = 14 + ((len(libs) + 4) // 5) * 42
        f.rect(30, y, 800, bh, hue, rx=12, sw=1.4)
        f.text(46, y + 28, name, 15, hue[0], 700); f.text(46, y + 46, sub, 11.5, MUTED)
        x0, cw = 190, 126
        for k, (lib, d) in enumerate(libs):
            col, row = k % 5, k // 5
            x = x0 + col * (cw + 1.5)
            yy = y + 8 + row * 42
            f.rect(round(x, 1), yy, cw - 6, 38, (hue[0], "#ffffff"), rx=8, sw=1.1)
            f.text(round(x + 8, 1), yy + 16, lib, 12.5, hue[0], 700)
            f.text(round(x + 8, 1), yy + 31, d, 10.5, MUTED)
        y += bh + 10
    # core column
    f.rect(850, 90, 260, 236, STACK, rx=12, sw=1.4)
    f.text(866, 118, "GeoStack core", 15, STACK[0], 700); f.text(866, 136, "data + composition", 11.5, MUTED)
    for k, (lib, d) in enumerate([("pipekit", "Operators, pipelines, DA cycles"), ("GeoToolz", "six packages on GeoArray"), ("GeoToolz · xarray", "xrtoolz · xrops · xrproducts"), ("georeader", "readers (spaceml-org)")]):
        yy = 146 + k * 44
        f.rect(866, yy, 228, 40, (STACK[0], "#ffffff"), rx=8, sw=1.1, dash=(lib == "georeader"))
        f.text(878, yy + 17, lib, 13, STACK[0], 700); f.text(878, yy + 32, d, 11, MUTED)
    f.text(30, 390, "on JAX · Equinox · lineax · optimistix · NumPyro · xarray", 12, MUTED)
    return f.svg()

if __name__ == "__main__":
  OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
  for n, fn in [("loop", loop), ("trip", trip), ("stack_grid", grid)]:
    (OUT / f"{n}.svg").write_text(fn())
