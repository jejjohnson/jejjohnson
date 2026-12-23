import sys
from pathlib import Path
from figs import S, INK, MUTED, LINE, BORDER, KNOW, STACK, BENCH, APPS, NUM, ML, MOD
OCEAN = ("#1d4ed8", "#eff6ff"); CH4 = ("#be123c", "#fff1f2"); EXT = ("#b45309", "#fff7ed")
LIT = ("#9a3412", "#fff7ed"); GRAM = ("#6d28d9", "#f5f3ff"); DICT = ("#0f766e", "#f0fdfa"); ENC = ("#1d4ed8", "#eff6ff")

def rows_fig(f, layers, x0=190, cw=126, ncol=5, y=90, wbox=800):
    for name, sub, hue, items in layers:
        bh = 14 + ((len(items) + ncol - 1) // ncol) * 42
        f.rect(30, y, wbox, bh, hue, rx=12, sw=1.4)
        f.text(46, y + 28, name, 15, hue[0], 700); f.text(46, y + 46, sub, 11.5, MUTED)
        for k, (a, d) in enumerate(items):
            col, row = k % ncol, k // ncol
            x = x0 + col * (cw + 1.5); yy = y + 8 + row * 42
            f.rect(round(x, 1), yy, cw - 6, 38, (hue[0], "#ffffff"), rx=8, sw=1.1)
            f.text(round(x + 8, 1), yy + 16, a, 12.5, hue[0], 700)
            f.text(round(x + 8, 1), yy + 31, d, 10.5, MUTED)
        y += bh + 10
    return y

def side(f, title, sub, hue, items, y0=90, h=None):
    h = h or 52 + len(items) * 44
    f.rect(850, y0, 260, h, hue, rx=12, sw=1.4)
    f.text(866, y0 + 28, title, 15, hue[0], 700); f.text(866, y0 + 46, sub, 11.5, MUTED)
    for k, (a, d) in enumerate(items):
        yy = y0 + 56 + k * 44
        f.rect(866, yy, 228, 40, (hue[0], "#ffffff"), rx=8, sw=1.1)
        f.text(878, yy + 17, a, 13, hue[0], 700); f.text(878, yy + 32, d, 11, MUTED)

def kb():
    f = S(1140, 420, "GeoKnowledge: a knowledge base of geoscience computing written as four books (literature, grammar, dictionary, encyclopedia), checked by the geokb tool, with lenses, courses and applications around it.")
    f.text(30, 42, "GeoKnowledge: four books about geoscience computing, checked by a tool", 22, INK, 700)
    f.text(30, 66, "a problem is a sentence, each step has a verb, each verb is done by a method, and every method says what its name hides", 13.5, MUTED)
    y = rows_fig(f, [
        ("Literature", "164 worked problems", LIT, [("methane", "a plume's flux"), ("ocean", "sea level maps"), ("extremes", "return levels"), ("floods", "and more"), ("one sentence", "given → wanted")]),
        ("Grammar", "how the words combine", GRAM, [("verbs", "11 core verbs"), ("nouns", "what a step works on"), ("properties", "facts about the data"), ("phrasebook", "patterns that recur"), ("syllabus", "an order to learn in")]),
        ("Dictionary", "253 methods + words", DICT, [("what it hides", "the quiet assumptions"), ("the maths", "260 symbols"), ("its contract", "what goes in and out"), ("its code", "281 GeoStack links"), ("neighbours", "rivals and relatives")]),
        ("Encyclopedia", "781 pieces of evidence", ENC, [("cost", "time and memory"), ("accuracy", "on the bench"), ("failures", "how it misleads"), ("sources", "each claim attested"), ("field guide", "when to use what")]),
    ])
    side(f, "Around it", "how to look, how to learn", KNOW, [("six lenses", "data levels to judgement"), ("eighteen courses", "built chapters, code that runs"), ("applications", "methane, ocean, extremes"), ("geokb", "validate, select, render")], h=y - 100)
    f.text(30, y + 6, "read it as the Lexicon: one searchable page of 2189 entries, at jejjohnson.github.io/geoknowledge/lexicon.html", 12, MUTED)
    f.h = y + 30
    return f.svg()

def bench():
    f = S(1140, 420, "GeoBench: thirty scenarios with a known truth (methane, ocean, extremes), each with variants that should pass or fail, run on NumPy and GeoStack backends and scored against a tolerance; the results go back to GeoKnowledge as evidence.")
    f.text(30, 42, "GeoBench: methods put to worlds whose truth we know", 22, INK, 700)
    f.text(30, 66, "a claimed error becomes a measured one · each variant says in advance whether the method should pass or fail", 13.5, MUTED)
    y = rows_fig(f, [
        ("Methane", "6 scenarios", CH4, [("point source", "500 kg/h · 7 variants"), ("empty or leaking", "5 variants"), ("detection curve", "from overpasses"), ("annual emissions", "on-off facility"), ("basin XCH₄ field", "3 overpasses"), ("detector pair", "faint sources")]),
        ("Ocean", "15 scenarios", OCEAN, [("Gulf Stream-like", "4 altimeters"), ("geostrophic", "currents from a map"), ("SST under clouds", "a month of gaps"), ("SLA forecast", "vs persistence"), ("Florida Current", "a cable record"), ("Argo float", "2 scenarios"), ("Gulf Stream SST", "2 scenarios"), ("climate indices", "2 with El Niño"), ("and 4 more", "tracks, blooms, chaos")]),
        ("Extremes", "9 scenarios", EXT, [("heatwave", "a warming GEV"), ("hottest day", "Madrid, each year"), ("hot years", "Madrid, the chance"), ("next day", "Madrid, 2 scenarios"), ("rain tomorrow", "Madrid, the chance"), ("mean high map", "Spain's stations"), ("yearly rain", "where no gauge is"), ("unseen regions", "a map's real error")]),
    ])
    steps = [("a world", "a referee makes the truth"), ("an instrument", "simulated, with noise"), ("the plan", "the knowledge base's pick"), ("a score", "against a tolerance"), ("evidence", "copied back, with commit")]
    f.rect(850, 90, 260, 62 + 5 * 44, BENCH, rx=12, sw=1.4)
    f.text(866, 118, "One scenario", 15, BENCH[0], 700); f.text(866, 136, "NumPy and GeoStack backends", 11.5, MUTED)
    gap = 44
    for k, (a, d) in enumerate(steps):
        yy = 148 + k * gap
        f.rect(866, round(yy, 1), 228, round(gap - 4, 1), (BENCH[0], "#ffffff"), rx=8, sw=1.1)
        f.text(878, round(yy + 17, 1), a, 13, BENCH[0], 700); f.text(878, round(yy + 32, 1), d, 11, MUTED)
    y = max(y, 90 + 62 + 5 * 44 + 12)
    f.text(30, y + 6, "30 scenarios · 145 variants, every one behaving as its scenario expects · 43 methods timed in four cost batches", 12, MUTED)
    f.h = y + 30
    return f.svg()

if __name__ == "__main__":
    o = Path(sys.argv[1])
    for n, fn in [("geoknowledge_grid", kb), ("geobench_grid", bench)]:
        (o / f"{n}.svg").write_text(fn())
