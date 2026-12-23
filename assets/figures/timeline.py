from figs import S, INK, MUTED, LINE, BORDER, KNOW, STACK, BENCH, APPS, NUM, ML, MOD
from pathlib import Path
import sys
T = {"kern": ("#7e22ce", "#faf5ff"), "info": ("#0f766e", "#f0fdfa"), "ocean": ("#1d4ed8", "#eff6ff"),
     "ch4": ("#be123c", "#fff1f2"), "ext": ("#b45309", "#fff7ed"), "oth": ("#475569", "#f1f5f9")}
# (year label, [(paper, venue, lead?, topic)], [code chips])
# (year, [(paper, venue, lead?, topic, code then, redo now with)], [extra lines in the "now" column])
rows = [
 ("2009–13", [("B.S. oceanography + mathematics", "Florida Tech", None, "oth", "", "")], []),
 ("2013–16", [("M.S. thesis: Schrödinger eigenmaps for manifold", "RIT", None, "kern", "manipy", "manipy · kernellib"), ("   alignment of multimodal hyperspectral images", "", None, "kern", "", ""),
              ("Wind-driven circulation in the Indian River Lagoon", "J. Coastal Res. 2016", 0, "ocean", "", "gridax · sesmax · geophysix")], []),
 ("2017", [], []),
 ("2018", [], []),
 ("2019", [("Accounting for input noise in GP parameter retrieval", "IEEE GRSL", 1, "kern", "uncertain_gps · gp_error_propagation", "pyrox-gp · gaussx · integrix")], []),
 ("2020", [("Kernel methods and their derivatives", "PLOS ONE", 1, "kern", "kernellib", "kernellib"),
           ("Disentangling derivatives, uncertainty and error in GPs", "arXiv", 1, "kern", "uncertain_gps", "pyrox-gp · kernellib"),
           ("Information theory in density destructors", "arXiv", 1, "info", "rbig", "rbig · gauss_flows"),
           ("Estimation of oceanic particulate organic carbon", "ISPRS Annals", 0, "ocean", "", "GeoToolz · radiomax"),
           ("RotNet: stellar rotation periods with CNNs", "arXiv", 1, "oth", "", "")], []),
 ("2021", [("PhD thesis: Estimating information in Earth system data", "U. València", None, "info", "rbig · pysim · uncertain_gps", "rbig · gauss_flows · pyrox-gp"),
           ("Gaussianizing the Earth", "IEEE GRS Magazine", 1, "info", "rbig", "rbig · gauss_flows"),
           ("Learning relevant features of optical water types", "IEEE GRSL", 0, "kern", "", "kernellib · radiomax"),
           ("Spatio-temporal Gaussianization flows for extremes", "EGU21", 0, "info", "rbig_jax", "gauss_flows · pyrox-xtreme")], []),
 ("2022", [("Neural fields for fast, scalable ocean interpolation", "NeurIPS ML4PS", 1, "ocean", "ml4ssh · nerf4ssh", "geonnax · vardax · functax"),
           ("The kernelized Taylor diagram", "arXiv", 0, "kern", "", "kernellib · diagnostix"),
           ("Orthonormal convolutions for RBIG", "arXiv", 0, "info", "rbig_jax", "gauss_flows")], []),
 ("2023", [("OceanBench: the sea surface height edition", "NeurIPS D&B", 1, "ocean", "oceanbench · jaxsw", "GeoBench · sesmax · filterax")], []),
 ("2024", [("SPDE priors for neural data assimilation (v1)", "arXiv", 0, "ocean", "", "pyrox-lgm · vardax · filterax"),
           ("AI weather forecasts for anticipated attribution", "Earth's Future 2025", 0, "ext", "ddf", "")], []),
 ("2025", [("OceanBench: global ocean forecasting", "NeurIPS D&B", 0, "ocean", "oceanbench (Mercator)", "GeoBench · diagnostix"),
           ("Information measures via multidim. Gaussianization", "IEEE TPAMI", 0, "info", "rbig · rbig_jax", "rbig · gauss_flows"),
           ("Attribution of Spain's 2024 extreme precipitation", "preprint", 0, "ext", "", "pyrox-xtreme · diagnostix"),
           ("Operational ML for CH₄ point-source detection", "arXiv", 0, "ch4", "marss2l", "GeoToolz · radtrax · pipekit")], []),
 ("2026", [("Annual methane emissions from oil-gas point sources", "EarthArXiv", 0, "ch4", "", "plumax · radtrax · argminax"),
           ("Temperature and precipitation extremes across Spain", "EGUsphere", 0, "ext", "st_evt · jbayesevt", "pyrox-xtreme · diagnostix"),
           ("Best practices in deep learning for oceanography", "EGUsphere", 0, "ocean", "", "geonnax · GeoToolz")],
  []),
]
LH = 21
hs = [max(len(p), 2 if i < 2 else 1) * LH + 14 for i, (_, p, c) in enumerate(rows)]
top = 132
H = top + sum(hs) + 24
W = 1340
f = S(W, H, "A timeline from 2009 to 2026, year by year: where the work was done, every paper (lead author in bold, coloured by topic), the code written for it at the time, and the GeoStack packages that now handle that work.")
f.text(30, 42, "Seventeen years, paper by paper, then one system", 22, INK, 700)
f.text(30, 66, "where · papers (bold = lead author; colour = topic) · the code written for each at the time · the packages that now handle that work", 13.5, MUTED)
X_WHERE, X_PAP, X_THEN, X_NOW = 104, 318, 838, 1088
X_CODE = X_THEN
for x, t in [(X_WHERE, "where"), (X_PAP, "papers"), (X_THEN, "code then"), (X_NOW, "now handled by")]:
    f.text(x, 112, t, 13, MUTED, 700)
lx = W - 30
for i, (k, lab) in enumerate([("kern", "kernels + GPs"), ("info", "information"), ("ocean", "ocean"), ("ext", "extremes"), ("ch4", "methane")][::-1]):
    w = len(lab) * 11 * 0.58 + 18; lx -= w + 6
    f.chip(round(lx, 1), 24, lab, T[k], size=11, h=21, fill=T[k][1])
ys = []; y = top
for (yr, ps, cs), h in zip(rows, hs):
    ys.append(y)
    f.add(f'<line x1="30" y1="{y}" x2="{W-30}" y2="{y}" stroke="#e2e8f0"/>')
    f.add(f'<line x1="{X_CODE-9}" y1="{y+6}" x2="{X_CODE-9}" y2="{y+h-6}" stroke="#cbd5e1" stroke-dasharray="3 3"/>')
    f.text(30, y + 22, yr, 15 if len(yr) == 4 else 13, INK, 700)
    f.add(f'<line x1="{X_NOW-12}" y1="{y+6}" x2="{X_NOW-12}" y2="{y+h-6}" stroke="#cbd5e1" stroke-dasharray="3 3"/>')
    for k, (t, v, lead, tp, then, now) in enumerate(ps):
        yy = y + 22 + k * LH
        if t.strip():
            f.add(f'<circle cx="{X_PAP+5}" cy="{yy-4.5}" r="4.5" fill="{T[tp][0]}"/>' if not t.startswith(" ") else "")
        f.text(X_PAP + 16, yy, t.strip(), 12.5, INK if lead is not None else MUTED, 700 if lead else 400, italic=lead is None)
        if v:
            f.text(X_CODE - 18, yy, v, 11.5, MUTED, 400, "end")
        if then:
            f.text(X_THEN, yy, then, 11.5, MUTED, 400)
        if now:
            f.text(X_NOW, yy, now, 12, STACK[0], 700)
    y += h
yend = y
f.add(f'<line x1="30" y1="{yend}" x2="{W-30}" y2="{yend}" stroke="#e2e8f0"/>')
# where bars: (start row idx, frac, end row idx, frac, label lines, hue, dashed_end)
def Y(i, fr=0): return ys[i] + fr * hs[i] if i < len(ys) else yend
bars = [(0, 0, 1, 0, ["Florida Tech", "B.S."], ("#0369a1", "#e0f2fe"), 0),
        (1, 0, 2, 0, ["RIT, M.S.", "+ UTC Aerospace"], ("#0369a1", "#e0f2fe"), 0),
        (2, 0, 6, 0.67, ["Universitat de València", "PhD, ISP group", "", "+ FDL / Trillium", "2020–21"], ("#7e22ce", "#faf5ff"), 0),
        (6, 0.67, 8, 0.75, ["CNRS · IGE / MEOM", "Grenoble, postdoc", "Sep 2021 – Oct 2023"], ("#1d4ed8", "#eff6ff"), 0),
        (8, 0.75, 10, 0, ["CSIC · UCM · IGEO", "Oct 2023 – 2024"], ("#0f766e", "#f0fdfa"), 0),
        (10, 0, 12, 0, ["UNEP IMEO MARS", "remote", "since Jan 2025"], ("#be123c", "#fff1f2"), 0)]
for a, fa, b, fb, labs, hue, dash in bars:
    y0, y1 = Y(a, fa) + 3, Y(b, fb) - 3
    f.rect(X_WHERE, round(y0, 1), 196, round(y1 - y0, 1), hue, rx=8, sw=1.3)
    for k, l in enumerate(labs):
        f.text(X_WHERE + 12, round(y0 + 20 + k * 16, 1), l, 12 if k else 12.5, hue[0] if k == 0 else MUTED, 700 if k == 0 else 400)
Path(sys.argv[1]).write_text(f.svg())
print(H)
