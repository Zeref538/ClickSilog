"""Draw the codebase charts for the case study from the committed source.

    python docs/make_figures.py   ->  docs/img/code.png, docs/img/counts.png

There are no measured results for this project, so the figures only show what
is counted in the repo: JavaScript lines per folder under src/, and a table of
screens, services and cloud functions. Counting rules are printed on the images.
"""
import re
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "img"
SRC = ROOT / "src"

PROJ, GREY = "#a3361a", "#808080"
PAPER, INK, MUTED, GRID = "#ffffff", "#1c1917", "#6b645f", "#e7e5e4"

for f in (ROOT / "docs" / "fonts").glob("*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({
    "font.family": "Instrument Sans", "font.size": 11, "text.color": INK,
    "axes.facecolor": PAPER, "figure.facecolor": PAPER, "savefig.facecolor": PAPER,
    "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "axes.spines.top": False,
    "axes.spines.right": False, "axes.spines.left": False, "axes.grid": True,
    "axes.grid.axis": "x", "grid.color": GRID, "grid.linewidth": 0.8,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.axisbelow": True,
})


def app_files(folder):
    """JS files under a folder, tests excluded."""
    return [p for p in folder.rglob("*.js") if "__tests__" not in p.parts]


def lines(files):
    return sum(len(p.read_text(encoding="utf-8", errors="ignore").splitlines()) for p in files)


def stats():
    by_folder = {}
    for d in sorted(p for p in SRC.iterdir() if p.is_dir() and p.name != "__tests__"):
        fs = app_files(d)
        by_folder[d.name] = (len(fs), lines(fs))
    top = app_files(SRC)  # also counts the loose files directly in src/ (none expected)
    screens = {r: len(list((SRC / "screens" / r).glob("*.js")))
               for r in ("customer", "kitchen", "cashier", "admin")}
    shared = len(list((SRC / "screens").glob("*.js")))
    tests = sorted((SRC / "__tests__").rglob("*.test.js"))
    cases = sum(len(re.findall(r"^\s*(?:it|test)\(", p.read_text(encoding="utf-8"), re.M)) for p in tests)
    fn = (ROOT / "functions" / "index.js").read_text(encoding="utf-8")
    funcs = re.findall(r"^exports\.(\w+) = on", fn, re.M)
    docs = len(list((ROOT / "docs").glob("*.md")))
    return dict(by_folder=by_folder, total_files=len(top), total_lines=lines(top), screens=screens,
                shared=shared, test_files=len(tests), test_cases=cases, funcs=funcs, docs=docs)


def chart(s):
    items = sorted(s["by_folder"].items(), key=lambda kv: kv[1][1])
    fig, ax = plt.subplots(figsize=(11, 5.2))
    ax.barh([k for k, _ in items], [v[1] for _, v in items], 0.6, color=PROJ, edgecolor=PAPER, linewidth=2)
    for i, (k, (n, ln)) in enumerate(items):
        ax.text(ln, i, f"  {ln:,} lines, {n} files", va="center", fontsize=10.5)
    ax.set_xlim(0, max(v[1] for _, v in items) * 1.28)
    ax.tick_params(axis="y", length=0)
    ax.xaxis.set_major_formatter(lambda v, _: f"{v:,.0f}")
    ax.set_title("Where the code lives", loc="left", fontsize=15, fontweight="bold", pad=22)
    ax.text(0, 1.03, f"JavaScript lines per folder under src/, tests excluded. "
            f"{s['total_files']} files, {s['total_lines']:,} lines in all.",
            transform=ax.transAxes, fontsize=10, color=MUTED)
    fig.savefig(OUT / "code.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def table(s):
    sc = s["screens"]
    rows = [
        ("Customer screens", sc["customer"], "src/screens/customer/*.js"),
        ("Kitchen screens", sc["kitchen"], "src/screens/kitchen/*.js"),
        ("Cashier screens", sc["cashier"], "src/screens/cashier/*.js"),
        ("Admin screens", sc["admin"], "src/screens/admin/*.js"),
        ("Shared screens (home, login, table, dev)", s["shared"], "src/screens/*.js"),
        ("Service modules", s["by_folder"]["services"][0], "src/services/*.js"),
        ("Cloud Functions", len(s["funcs"]), "exports in functions/index.js"),
        ("Test files", s["test_files"], "src/__tests__/**/*.test.js"),
        ("Test cases", s["test_cases"], "it( and test( calls in those files"),
        ("Docs files", s["docs"], "docs/*.md"),
    ]
    fig, ax = plt.subplots(figsize=(11, 4.6)); ax.axis("off")
    fig.suptitle("What is in the repo, counted", fontsize=16, fontweight="bold", y=0.97)
    t = ax.table(cellText=[[a, str(b), c] for a, b, c in rows], colLabels=["Item", "Count", "Counted from"],
                 loc="center", cellLoc="left", colWidths=[0.42, 0.1, 0.48])
    t.auto_set_font_size(False); t.set_fontsize(11.5); t.scale(1, 1.9)
    for (i, j), cell in t.get_celld().items():
        cell.set_edgecolor(GRID)
        if i == 0:
            cell.set_facecolor("#1c1917"); cell.set_text_props(color="white", fontweight="bold")
        else:
            cell.set_facecolor("#f8e0d9" if j == 1 else "white")
        if j == 1:
            cell.get_text().set_ha("center"); cell.get_text().set_x(0.5)
    fig.savefig(OUT / "counts.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    s = stats()
    chart(s); table(s)
    print(s)
