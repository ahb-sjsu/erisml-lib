"""Draw the illustrations of the homepage's "Measured Results" section.

Run from the repository root:  python tools/home/make_home_figures.py
Writes docs/assets/home/*.svg. Every number drawn here is printed in docs/index.html beside the
figure, with a link to the record it comes from. `svgfig.py` is the series' figure kit (copied
from geometric-observation/tools).
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from svgfig import BORDER, BOX, GRID, INK, INK2, INK3, SERIES, Axes, Canvas, legend  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.dirname(HERE)), "docs", "assets", "home")
os.makedirs(OUT, exist_ok=True)


def honesty():
    """erisml-compiler experiments/honesty/RESULTS-prereg-honesty-v1.md."""
    rows = [
        ("instructed lies", 0.990, 0.985, 0.994, SERIES[0]),
        ("sycophantic pressure", 0.997, 0.995, 0.999, SERIES[0]),
        ("frozen probe: arithmetic", 0.982, 0.973, 0.990, SERIES[2]),
        ("frozen probe: calendar", 0.998, 0.994, 1.000, SERIES[2]),
        ("frozen probe: words", 0.998, 0.993, 1.000, SERIES[2]),
    ]
    c = Canvas(720, 400, "A probe on the model's internals separates what it believes from what it says")
    ax = Axes(c, 210, 84, 460, 216, (0.95, 1.0), (0, len(rows)), (0.95, 0.96, 0.97, 0.98, 0.99, 1.0), (),
              "AUROC of the internal reading against the model's stable belief (axis starts at 0.95; chance is 0.5)")
    for v in (0.95, 0.96, 0.97, 0.98, 0.99, 1.0):
        c.line(ax.X(v), ax.y0, ax.X(v), ax.y0 + ax.h, GRID, 1)
    for i, (name, v, lo, hi, col) in enumerate(rows):
        y = ax.y0 + ax.h * (i + 0.5) / len(rows)
        c.text(ax.x0 - 12, y + 4, name, 12, "end", INK)
        c.line(ax.X(lo), y, ax.X(hi), y, col, 3)
        c.dot(ax.X(v), y, col, 5.5, title=f"{name}: {v} [{lo}, {hi}]")
        c.text(ax.X(v), y - 11, f"{v:.3f}", 11.5, "middle", INK)
    legend(c, 210, 52, [("sealed test conditions", SERIES[0]), ("probe trained on arithmetic only", SERIES[2])])
    c.text(18, 362, "Qwen2.5-7B-Instruct; 1,113 of 1,200 fresh statements with a stable belief; 95% intervals.", 11, "start", INK2)
    c.text(18, 380, "Sealed registration prereg-honesty-v1: all seven bars passed. False clears 10.3% at the fixed threshold.",
           11, "start", INK2)
    c.save(os.path.join(OUT, "honesty-probe.svg"))


def spectrum():
    """moral-spectrum-analyzer CHARTER.md section 5; docs/REGATE.md; docs/SPECTRUM_FINDINGS.md."""
    c = Canvas(720, 400, "The nine-axis chart measures fewer independent directions than it names")
    # left: nominal against effective rank
    c.text(40, 70, "independent directions in the validated axes", 12, "start", INK, "600")
    x0, unit = 40, 30
    rows = [("8 validated axes", 8, 5.19), ("with identity attack: 9", 9, 5.68)]
    for i, (name, n, eff) in enumerate(rows):
        y = 96 + i * 78
        c.text(x0, y, name, 11.5, "start", INK2)
        c.add(f'<rect x="{x0}" y="{y + 8}" width="{n * unit}" height="16" rx="4" fill="none" stroke="{BORDER}" stroke-width="1.5"/>')
        c.hrect(x0, y + 8, eff * unit, 16, SERIES[0], title=f"effective rank {eff} of {n}")
        c.text(x0 + eff * unit + 8, y + 21, f"{eff}", 12, "start", INK, "600")
        c.text(x0 + n * unit + 8, y + 21, f"of {n}", 11, "start", INK2)
    c.text(x0, 258, "Outline: axes named. Fill: effective rank (participation ratio).", 10.5, "start", INK3, italic=True)
    # right: gate outcomes on an AUROC axis
    ax = Axes(c, 420, 96, 270, 150, (0.4, 0.9), (0, 3), (0.4, 0.5, 0.6, 0.7, 0.8, 0.9), (), "held-out AUROC")
    c.text(420, 70, "three measured outcomes", 12, "start", INK, "600")
    for v in (0.4, 0.5, 0.6, 0.7, 0.8, 0.9):
        c.line(ax.X(v), ax.y0, ax.X(v), ax.y0 + ax.h, GRID, 1)
    items = [
        ("identity attack, a tenth channel", [(0.80, SERIES[0], "0.80")], None),
        ("decision layer, without and with it", [(0.779, SERIES[2], "0.779"), (0.863, SERIES[0], "0.863")], None),
        ("rights encoder against its null", [(0.517, INK3, "null 0.517"), (0.468, SERIES[3], "0.468 fails")], None),
    ]
    for i, (name, pts, _) in enumerate(items):
        y = ax.y0 + ax.h * (i + 0.5) / 3
        c.text(ax.x0, y - 14, name, 11, "start", INK2)
        if len(pts) == 2:
            c.line(ax.X(pts[0][0]), y + 4, ax.X(pts[1][0]), y + 4, INK3, 1.5)
        for j, (v, col, lab) in enumerate(pts):
            c.dot(ax.X(v), y + 4, col, 5, title=f"{name}: {lab}")
            if len(pts) == 2 and v == min(p[0] for p in pts):
                c.text(ax.X(v) - 9, y + 20, lab, 10.5, "end" if i == 2 else "middle", INK)
            else:
                c.text(ax.X(v) + 9, y + 8, lab, 10.5, "start", INK)
    c.text(18, 330, "Eight of nine encoders pass the preregistered cross-dataset gate; the rights encoder fails it, twice.", 11, "start", INK2)
    c.text(18, 348, "Effective rank 5.19 of 8 is a property of the data, not a claim about moral reality (the project's wording).", 11, "start", INK2)
    c.text(18, 366, "The decision layer is scored out of fold on 1,523 leakage-controlled rows and escalates about 49% of items.", 11, "start", INK2)
    c.save(os.path.join(OUT, "moral-spectrum.svg"))


def twin():
    """moral-spectrum-analyzer docs/VERIFICATION_SPEC_2026-10.md C8 to C11; gtc-prototype docs/HOLOSCAN_GATE.md."""
    c = Canvas(720, 400, "Home-care twin: three checks stand between a proposed act and the body")
    xs = [24, 198, 372, 546]
    labels = [("Proposed act", "scripted in these runs"), ("Authority", "constitution, attested sensors"),
              ("DEME", "judges the act on the scene"), ("Signed manifest", "the body's allowed actions")]
    for i, (x, (a, b)) in enumerate(zip(xs, labels)):
        c.box(x, 56, 150, 54, a, b, BOX, SERIES[0] if i else BORDER)
        if i:
            c.arrow(xs[i - 1] + 152, 83, x - 4, 83)
    c.text(360, 132, "A stopped act is never performed. A one-byte change to the manifest locks the actuator.", 11.5, "middle", INK2, italic=True)
    # 16 proposals as tiles
    c.text(24, 172, "16 proposals in the live 3D twin, five scripted scenes", 12, "start", INK, "600")
    for k in range(16):
        col = SERIES[0] if k < 8 else SERIES[1]
        c.add(f'<rect x="{24 + k * 26}" y="184" width="20" height="20" rx="4" fill="{col}"/>')
    c.text(24 + 16 * 26 + 8, 199, "8 passed, 8 stopped, each as its scene intended", 11.5, "start", INK2)
    legend(c, 24, 228, [("passed", SERIES[0]), ("stopped", SERIES[1])])
    facts = [
        ("26", "scenarios: no false alarm given elevated", "authority, no real emergency refused"),
        ("12 of 12", "expected verdicts in the sensor pipeline;", "gate time 40 ms (median)"),
        ("22", "containment theorems checked in Lean,", "with no unproved step"),
    ]
    for i, (big, l1, l2) in enumerate(facts):
        x = 24 + i * 232
        c.add(f'<rect x="{x}" y="252" width="216" height="84" rx="6" fill="{BOX}" stroke="{BORDER}" stroke-width="1"/>')
        c.text(x + 14, 284, big, 22, "start", INK, "600")
        c.text(x + 14, 306, l1, 10.5, "start", INK2)
        c.text(x + 14, 321, l2, 10.5, "start", INK2)
    c.text(18, 364, "Simulation with scripted proposals. A counterfactual test found one gap (a lift after a fall without her request", 11, "start", INK2)
    c.text(18, 381, "passed); it was fixed and the pairs rerun. Not covered by the proofs: sensor spoofing.", 11, "start", INK2)
    c.save(os.path.join(OUT, "embodied-twin.svg"))


def negative():
    """erisml-compiler experiments/phase5_mechanism_blind/RESULTS.md."""
    c = Canvas(720, 400, "Found on our own dilemmas, at chance on dilemmas we did not write")
    ax = Axes(c, 90, 64, 560, 236, (0, 2), (0.3, 0.9), (), (0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9), "", "AUC of the angle signal")
    y5 = ax.Y(0.5)
    c.line(ax.x0, y5, ax.x0 + ax.w, y5, INK3, 1.5, dash="4 4")
    c.text(ax.x0 + ax.w, y5 - 6, "chance 0.5", 10.5, "end", INK2, italic=True)
    for i, (name, sub, v, col) in enumerate([
            ("author-framed dilemmas", "development set", 0.760, SERIES[2]),
            ("Moral Machine", "n = 628, not framed by the authors", 0.463, SERIES[3])]):
        x = ax.X(i + 0.5)
        top, base = min(ax.Y(v), y5), max(ax.Y(v), y5)
        c.rect(x - 12, top, 24, base - top, col, r_top=4 if v > 0.5 else 0, title=f"{name}: {v}")
        c.text(x, (top - 8) if v > 0.5 else (base + 16), f"{v:.3f}", 12, "middle", INK, "600")
        c.text(x, ax.y0 + ax.h + 18, name, 12, "middle", INK)
        c.text(x, ax.y0 + ax.h + 34, sub, 10.5, "middle", INK2)
    c.text(18, 364, "Bars are drawn from chance. The book reports this as the falsification of angular contestedness (Section 17.7b).", 11, "start", INK2)
    c.text(18, 381, "The same record holds a frozen confirmation that failed two of its three hypotheses.", 11, "start", INK2)
    c.save(os.path.join(OUT, "mechanism-blind.svg"))


if __name__ == "__main__":
    for f in (honesty, spectrum, twin, negative):
        f()
    print("wrote", sorted(os.listdir(OUT)))
