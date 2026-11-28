"""FIGURE BRIEF

Message: Across all three assumed speeds and both cost models, ML-KEM-768
and ML-KEM-1024 exceed both time horizons by orders of magnitude, and only
ML-KEM-512 with quantum sieving at the stress speed reaches 30 years.
Reader's first glance should land on: The interval from the stored-qubit
deadline to the ML-KEM-768 quantum-sieving dot, and the break probability
within that deadline.
Form: Paired horizontal ranges on one logarithmic time axis in years.
Panels: One, with six labelled parameter sets.
Encoding table (variable -> channel -> levels):
  Parameter set -> row -> three ML-KEM and three FrodoKEM parameter sets.
  Break time -> horizontal position -> 2^lambda / R, expressed in years.
  Cost model -> colour and order within a row -> classical sieving (blue,
    upper bar) and quantum sieving (reddish purple, lower bar).
  R in operations per second -> left end, dot, right end -> 2^80 (stress),
    2^60, 2^40, respectively.
  Available time -> labelled grey lines -> solid for the 31.10-day deadline,
    dashed for the 30-year record. A short dotted mark locates the age of the
    universe at the foot of the scale.
Curves per panel: None. Twelve ranges show two cost models for six schemes.
Legend: The two samples in the upper right identify the cost models. The
  adjacent speed key explains both ends and the centre dot in reading order.
Target width: 17.9 cm at 1:1. Height 6.45 cm. Base type 7 pt, DejaVu Sans.
Palette (and validator result): PASS for the data and reference inks
  #0072B2, #CC79A7, #555555 in drawing order. The thresholds are 15 for
  normal vision and 8 for each CVD simulation. Minimum delta-E values are 15.5 (normal),
  9.6 (protan), 14.5 (deutan), and 13.9 (tritan). Text is #222222 on white.
What could be misread, and how the figure prevents it: Bar ends represent
  assumed throughputs. The speed key identifies the fastest end explicitly.
  A short leader marks the ML-KEM-512 quantum-sieving endpoint at 4.25 yr,
  just inside the 30-year horizon. The ML-KEM-768 bracket starts at the
  stored-qubit deadline and ends below the quantum-sieving dot at 2^60.
  The ratio below the bracket repeats the 31.10-day duration. A smaller
  label at the classical-sieving dot gives the companion ratio and probability.
Sources of numbers: compute_points() computes the 36 records from the
  core-SVP exponents of Supplementary Note 5 (the table of
  security/si_design_rule_margins.py, compared by check_exponents()) in the
  linear cost model of Proposition 1: break time 2^lambda / R, probability
  min(1, T R / 2^lambda) of a break within the stored-qubit deadline
  T = 30 days + 1 day x ln 3 (and within the 30-year record horizon). The age
  of the universe is 1.38 x 10^10 years. A year is 365.25 days. The annotated
  multipliers divide the break times by the deadline in years. The 4.25-year
  label rounds the ML-KEM-512 stress-speed break time. check_quoted_numbers()
  asserts every value that the paper quotes from this figure.

Prepared on 2026-11-28 from the authors' brief. Run from any directory: writes
fig_margins.pdf, fig_margins.png and fig_margins_source_data.csv next to this
script and prints the audit of the rendered figure.
"""

import csv
import math
import os
import re
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np


HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "tools"))   # scifig.py
NAME = "fig_margins"
SCHEMES = (
    "ML-KEM-512", "ML-KEM-768", "ML-KEM-1024",
    "FrodoKEM-640", "FrodoKEM-976", "FrodoKEM-1344",
)
CLASSICAL = "classical sieving"
QUANTUM = "quantum sieving"
BLUE, PURPLE, GREY = "#0072B2", "#CC79A7", "#555555"
INK, PAPER = "#222222", "#FFFFFF"
MODELS = ((CLASSICAL, BLUE, 2.8), (QUANTUM, PURPLE, -2.8))
SPEEDS = (80, 60, 40)
TIME = "break_time_years_2^lambda_over_R"
PROBABILITY = "P_break_within_deadline_31.10_days"
DEADLINE_DAYS = 30.0 + np.log(3.0)
DEADLINE = DEADLINE_DAYS / 365.25
RECORD = 30.0
UNIVERSE = 1.38e10
LAMBDA = {   # core-SVP exponents (classical sieving, quantum sieving), Supplementary Note 5
    "ML-KEM-512": (118, 107), "ML-KEM-768": (183, 166), "ML-KEM-1024": (256, 232),
    "FrodoKEM-640": (145, 132), "FrodoKEM-976": (210, 191), "FrodoKEM-1344": (275, 250),
}
COLUMNS = [
    "scheme", "cost_model", "lambda_bits", "log2_R_ops_per_s", TIME, "log10_break_time_years",
    PROBABILITY, "log10_P_deadline", "P_break_within_30_years", "log10_P_30_years",
]


def compute_points():
    """The 36 plotted records, formatted as in the Source Data file."""
    year = 365.25 * 86400
    deadline = 30 * 86400 + 24 * 3600 * math.log(3)
    horizon = RECORD * year
    points = {}
    for scheme in SCHEMES:
        for (model, _, _), lam in zip(MODELS, LAMBDA[scheme]):
            for speed in SPEEDS:
                t_break = 2.0 ** (lam - speed)
                p_deadline = min(1.0, deadline * 2.0 ** speed / 2.0 ** lam)
                p_horizon = min(1.0, horizon * 2.0 ** speed / 2.0 ** lam)
                values = (
                    scheme, model, lam, speed, "%.4e" % (t_break / year), "%.2f" % math.log10(t_break / year),
                    "%.3e" % p_deadline, "%.2f" % math.log10(p_deadline),
                    "%.3e" % p_horizon, "%.2f" % math.log10(p_horizon),
                )
                points[scheme, model, speed] = dict(zip(COLUMNS, (str(v) for v in values)))
    return COLUMNS, points


def check_exponents():
    """The exponents above are those of the margin table of the Supplement."""
    text = (REPO / "security" / "si_design_rule_margins.py").read_text(encoding="utf-8")
    for scheme, (lc, lq) in LAMBDA.items():
        assert re.search(r'"%s":\s*\(%d,\s*%d,' % (re.escape(scheme), lc, lq), text), scheme


def write_source_data(columns, points):
    with (HERE / f"{NAME}_source_data.csv").open(
        "w", newline="", encoding="utf-8"
    ) as destination:
        writer = csv.DictWriter(destination, fieldnames=columns)
        writer.writeheader()
        for scheme in SCHEMES:
            for model, _, _ in MODELS:
                writer.writerows(points[scheme, model, speed] for speed in SPEEDS)


def deadline_annotation(point, deadline_label):
    gap = np.log10(float(point[TIME]) / DEADLINE)
    coefficient, exponent = f"{float(point[PROBABILITY]):.1e}".split("e")
    return (
        rf"$10^{{{gap:.1f}}}$ times {deadline_label}" + "\n"
        + "break probability $" + rf"{coefficient}\times10^{{{int(exponent)}}}$"
    )


def draw_figure(points):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Rectangle
    from matplotlib.ticker import NullLocator

    import scifig

    validation = scifig.validate_palette([BLUE, PURPLE, GREY])
    if not validation["pass"]:
        raise ValueError("The data and reference palette failed validation.")

    W, H = scifig.setup(width=17.9, height_cm=6.45, base_pt=7.0)
    plt.rcParams.update({
        "figure.constrained_layout.use": False, "text.color": INK,
        "axes.labelcolor": INK, "axes.edgecolor": GREY,
        "xtick.color": INK, "ytick.color": INK,
        "figure.facecolor": PAPER, "axes.facecolor": PAPER,
    })
    fig = plt.figure(figsize=(W, H))

    # scifig.save applies a tight crop plus 0.02 inches of padding. This
    # white page background sets the physical trim size in both exports.
    pad = 0.02
    fig.add_artist(Rectangle(
        (pad / W, pad / H), 1 - 2 * pad / W, 1 - 2 * pad / H,
        transform=fig.transFigure, facecolor=PAPER, edgecolor="none",
        linewidth=0, zorder=-10, clip_on=False,
    ))

    # Vertical coordinates are typographic points above the time axis.
    page_width, page_height = 72 * W, 72 * H
    left, right, bottom, top = 63, 5, 26, 3
    plot_height = page_height - bottom - top
    ax = fig.add_axes((
        left / page_width, bottom / page_height,
        (page_width - left - right) / page_width, plot_height / page_height,
    ))
    ax.set_xscale("log")
    ax.set_xlim(10.0 ** -2.9, 10.0 ** 65.4)
    ax.set_ylim(0, plot_height)
    row_y = dict(zip(SCHEMES, (120, 97, 63, 43, 26, 9)))
    bar_width, dot_size = 3.0, 4.8

    for scheme, y in row_y.items():
        for model, colour, offset in MODELS:
            fast, middle, slow = (
                float(points[scheme, model, speed][TIME]) for speed in SPEEDS
            )
            ax.hlines(y + offset, fast, slow, color=colour, lw=bar_width,
                      capstyle="butt", zorder=3)
            ax.scatter(middle, y + offset, s=dot_size**2, facecolor=colour,
                       edgecolor=PAPER, linewidth=0.65, zorder=4)

    line_top = 132
    for x, label, style, alignment, dx in (
        (DEADLINE, f"stored qubit\n{DEADLINE_DAYS:.2f}-day deadline", "solid", "right", -2.6),
        (RECORD, "classical record\n30 years", (0, (3.6, 2.1)), "left", 2.6),
    ):
        ax.vlines(x, 0, line_top, color=GREY, lw=0.8, linestyles=style, zorder=1)
        ax.annotate(label, xy=(x, line_top), xytext=(dx, 3),
                    textcoords="offset points", ha=alignment, va="bottom",
                    fontsize=6.7, linespacing=1.1)

    ax.vlines(UNIVERSE, 0, 18, color=GREY, lw=0.65,
              linestyles=(0, (1.0, 1.7)), zorder=1)
    ax.annotate("age of the universe\n" + r"$1.38\times10^{10}$ yr",
                xy=(UNIVERSE, 1.8), xytext=(3.5, 0), textcoords="offset points",
                ha="left", va="bottom", fontsize=6.3, color=GREY, linespacing=1.05)

    # At print size the fastest ML-KEM-512 point clears the record line by 1.9 mm.
    stress_speed = SPEEDS[0]
    stress_time = float(points["ML-KEM-512", QUANTUM, stress_speed][TIME])
    stress_y = row_y["ML-KEM-512"] + MODELS[1][2]
    ax.annotate(rf"{stress_time:.2f} yr at $2^{{{stress_speed}}}$ ops/s",
                xy=(stress_time, stress_y - bar_width / 2),
                xytext=(12, -7), textcoords="offset points",
                ha="left", va="center", fontsize=6.3, color=GREY,
                arrowprops=dict(arrowstyle="-", relpos=(0, 0.5), color=PURPLE,
                                lw=0.65, shrinkA=1, shrinkB=0))

    focus = "ML-KEM-768"
    quantum = points[focus, QUANTUM, 60]
    classical = points[focus, CLASSICAL, 60]
    quantum_time = float(quantum[TIME])
    quantum_y = row_y[focus] + MODELS[1][2]
    classical_y = row_y[focus] + MODELS[0][2]
    gap_y = quantum_y - 6.2
    ax.vlines(quantum_time, gap_y, quantum_y - dot_size / 2,
              color=GREY, lw=0.6, zorder=2)
    ax.annotate("", xy=(quantum_time, gap_y), xytext=(DEADLINE, gap_y),
                arrowprops=dict(arrowstyle="<->", color=GREY, lw=0.75,
                                shrinkA=0, shrinkB=0, mutation_scale=6))
    # A geometric mean centres the annotation on a logarithmic interval.
    ax.text(np.sqrt(DEADLINE * quantum_time), gap_y - 2.5,
            deadline_annotation(quantum, f"{DEADLINE_DAYS:.2f} days"),
            ha="center", va="top", fontsize=7.1, linespacing=1.15)
    ax.annotate(deadline_annotation(classical, "the deadline"),
                xy=(float(classical[TIME]), classical_y),
                xytext=(8, 4.8), textcoords="offset points",
                ha="left", va="bottom", fontsize=6.3, linespacing=1.1,
                arrowprops=dict(arrowstyle="-", relpos=(0, 0), color=BLUE,
                                lw=0.65, shrinkA=1.3, shrinkB=2.8))

    handles = [
        Line2D([], [], color=colour, lw=bar_width, solid_capstyle="butt",
               marker="o", markersize=dot_size, markeredgecolor=PAPER,
               markeredgewidth=0.65, label=model)
        for model, colour, _ in MODELS
    ]
    ax.legend(handles=handles, loc="upper right", ncol=2, fontsize=6.8,
              frameon=False, handlelength=2.7, handletextpad=0.55,
              borderpad=0.15, borderaxespad=0.15, columnspacing=1.5)
    ax.text(1, 135.3 / plot_height,
            r"speed $R$ (ops/s)   left $2^{80}$ (stress), dot $2^{60}$, right $2^{40}$",
            transform=ax.transAxes, ha="right", va="bottom", fontsize=6.4)

    ax.set_yticks(list(row_y.values()), labels=list(row_y))
    ax.tick_params(axis="y", length=0, pad=5.5, labelsize=6.7)
    for label in ax.get_yticklabels():
        if label.get_text() == focus:
            label.set_fontweight("bold")
    ax.spines["left"].set_visible(False)
    ticks = np.arange(0, 61, 10)
    ax.set_xticks(10.0**ticks,
                  labels=["1 yr"] + [rf"$10^{{{n}}}$ yr" for n in ticks[1:]])
    ax.xaxis.set_minor_locator(NullLocator())
    ax.tick_params(axis="x", length=2.5, pad=2, labelsize=6.5, color=GREY)
    ax.set_xlabel(r"time needed to break the key in the cost model, $2^{\lambda}/R$ (years)",
                  labelpad=3.0)

    report = scifig.audit(fig, target_width=17.9)
    if any(level == "FAIL" for level, _ in report):
        raise RuntimeError("The figure failed the publication audit.")
    scifig.save(fig, str(HERE / NAME))
    plt.close(fig)


def verify_against_cost_model(points):
    """Every plotted value is recomputed from the
    core-SVP exponent and the assumed speed (break time 2^lambda / R, probability min(1, T R / 2^lambda) within the
    deadline T = 30 d + 24 h ln 3) and compared with the formatted record."""
    year = 365.25 * 86400.0
    deadline_s = 30 * 86400.0 + 24 * 3600.0 * np.log(3.0)
    for (scheme, model, log2_r), row in points.items():
        lam = int(row["lambda_bits"])
        time_years = 2.0 ** (lam - log2_r) / year
        probability = min(1.0, deadline_s * 2.0 ** log2_r / 2.0 ** lam)
        assert abs(float(row[TIME]) / time_years - 1.0) < 1e-3, (scheme, model, log2_r, "time")
        assert abs(float(row[PROBABILITY]) / probability - 1.0) < 1e-3, (scheme, model, log2_r, "probability")
    print("verified %d plotted points against the cost model" % len(points))


def check_quoted_numbers(points):
    """The values that the paper quotes in the legend of this figure and in the Results."""
    assert f"{DEADLINE_DAYS:.2f}" == "31.10"
    quantum, classical = points["ML-KEM-768", QUANTUM, 60], points["ML-KEM-768", CLASSICAL, 60]
    assert f"{np.log10(float(quantum[TIME]) / DEADLINE):.1f}" == "25.5"
    assert f"{np.log10(float(classical[TIME]) / DEADLINE):.1f}" == "30.6"
    assert f"{float(quantum[PROBABILITY]):.1e}" == "3.3e-26"
    assert f"{float(classical[PROBABILITY]):.1e}" == "2.5e-31"
    within_record = [key for key, row in points.items() if float(row[TIME]) <= RECORD]
    assert within_record == [("ML-KEM-512", QUANTUM, 80)], within_record
    assert f"{float(points['ML-KEM-512', QUANTUM, 80][TIME]):.2f}" == "4.25"
    print("checked the values quoted in the paper")


if __name__ == "__main__":
    check_exponents()
    columns, points = compute_points()
    verify_against_cost_model(points)
    check_quoted_numbers(points)
    write_source_data(columns, points)
    # Keep the transient font cache within the manuscript directory.
    with TemporaryDirectory(prefix=".margins-mpl-", dir=HERE) as cache:
        os.environ["MPLCONFIGDIR"] = cache
        draw_figure(points)
