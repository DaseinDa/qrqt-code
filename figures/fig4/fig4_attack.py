"""FIGURE BRIEF

Message: After the SWAP leaves Bob with a dummy qubit, Eve can store the
intercepted qubit and lose fidelity during decryption, or measure it at once
and keep a classical record with time-independent fidelity.
Reader's first glance should land on: The SWAP and the fork marked "or"
leading to "store" and "measure at once", as in Fig. 2A.
Form: Left-to-right quantum circuit with a separate classical feed-forward path.
Panels: One schematic.
Encoding table (variable -> channel -> levels):
    Qubit identity -> wire position -> C, A, B, E, from top to bottom.
    Signal -> stroke -> solid charcoal qubit, dashed blue correction data,
        dashed green measurement record.
    Eve's choice -> lane and device -> upper vermilion memory, lower green meter.
    Elapsed time -> bracket -> memory decay over t, stable record over the same t.
    Fidelity -> equation at the output -> decaying stored copy, constant estimate.
Curves per panel: Zero data curves. Circuit wires and symbols are vector paths.
Legend: Direct labels on the wires, devices and outputs. The branch names sit
    above the memory and meter. "record, no decay" sits below the dashed green
    wire, opposite the meter label.
Target width: 17.9 cm at 1:1. Height: 6.45 cm. Body type: 7 pt DejaVu Sans.
Palette: The categorical inks in first-use order are #0072B2 (classical bits),
    #D55E00 (storage), and #009E73 (immediate measurement). PASS with minimum
    OKLab distances (times 100) of 18.71 normal, 12.95 protan, 10.98 deutan,
    and 8.55 tritan. The #DCE9F5 channel fill, neutral framework and white
    paper are structural colours.
What could be misread, and how the figure prevents it: The fork marked "or"
    denotes a choice for one intercepted qubit. Solid wires stop at the meters.
    Filled blue dots mark classical junctions, and gaps mark unrelated wire
    crossings. Bob's incoming dummy state and Eve's two outputs are labelled
    separately.
Sources of numbers: The two analytic fidelities and the coherence-time
    convention follow the paper. No measurements or fitted quantities are used.

Prepared on 2026-11-28 from the authors' brief. Run from any directory: writes
fig4_attack.pdf and fig4_attack.png next to this script and prints the audit of the
rendered figure.
"""

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, PathPatch, Polygon
from matplotlib.path import Path
import numpy as np
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools"))   # scifig.py

import scifig


BLUE = "#0072B2"
VERMILION = "#D55E00"
GREEN = "#009E73"
BLUE_FILL = "#DCE9F5"
INK = "#222222"
EDGE = "#555555"
FRAME = "#B5B5B5"
WHITE = "#FFFFFF"
DASHED = (0, (2.65, 1.75))


def stroke(ax, points, color=INK, width=0.9, style="solid", layer=2):
    """A circuit stroke through millimetre coordinates, with y increasing down."""
    ax.add_patch(PathPatch(
        Path(points), facecolor="none", edgecolor=color, linewidth=width,
        linestyle=style, capstyle="butt", joinstyle="round", zorder=layer,
    ))


def arrow(ax, points, color, style="solid", width=0.9):
    """Terminate the specified wire with a small, solid vector arrowhead."""
    points = np.array(points, dtype=float)
    tip = points[-1].copy()
    direction = tip - points[-2]
    direction /= np.linalg.norm(direction)
    normal = np.array([-direction[1], direction[0]])
    base = tip - 1.55 * direction
    points[-1] = base + 0.32 * direction
    stroke(ax, points, color, width, style)
    ax.add_patch(Polygon(
        [tip, base + 0.64 * normal, base - 0.64 * normal],
        closed=True, facecolor=color, edgecolor="none", zorder=3,
    ))


def box(ax, left, top, right, bottom, edge=EDGE, fill=WHITE,
        width=0.8, radius=0.72, layer=3):
    ax.add_patch(FancyBboxPatch(
        (left, top), right - left, bottom - top,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        linewidth=width, edgecolor=edge, facecolor=fill, zorder=layer,
    ))


def label(ax, x, y, content, *, size=7.0, color=INK, align="center",
          weight="normal"):
    ax.text(x, y, content, ha=align, va="center", fontsize=size,
            color=color, fontweight=weight, zorder=6)


def dot(ax, x, y, radius, fill, edge=None, width=0.7):
    ax.add_patch(Circle(
        (x, y), radius, facecolor=fill, edgecolor=edge or fill,
        linewidth=width, zorder=4,
    ))


def meter(ax, x, y, edge=EDGE):
    """The same meter geometry identifies all three quantum measurements."""
    box(ax, x - 3.35, y - 2.60, x + 3.35, y + 2.60, edge=edge)
    theta = np.linspace(np.pi, 0, 35)
    dial = np.column_stack((x + 2.02 * np.cos(theta),
                            y + 1.03 - 1.73 * np.sin(theta)))
    stroke(ax, dial, edge, 0.72, layer=4)
    stroke(ax, [(x - 0.12, y + 1.08), (x + 1.50, y - 1.42)],
           edge, 0.82, layer=4)


def draw_circuit(ax):
    c, a, b, e = 10.65, 19.00, 32.10, 51.00
    store, measure = 44.25, 58.35
    swap, control, hadamard, readout = 28.55, 42.15, 53.35, 65.95
    fork, fork_end = 45.50, 50.35
    bits, x_gate, z_gate = 124.85, 116.40, 133.30
    mem_left, mem_right = 52.15, 108.40
    mem_top, mem_bottom = store - 3.08, store + 3.08
    record_meter = mem_left + 3.35
    relabel_left, relabel_right = 109.30, 140.40
    result_x = 147.95

    # Operator frames sit behind every wire that enters them.
    box(ax, 36.05, 1.35, 71.60, 23.0, edge=FRAME, width=0.57,
        radius=1.2, layer=0)
    box(ax, 22.70, 25.85, 34.40, 53.75, edge=FRAME, width=0.57,
        radius=0.90, layer=0)
    box(ax, 145.60, 1.35, 177.50, 37.55, edge=FRAME, width=0.57,
        radius=1.05, layer=0)

    label(ax, 1.65, 4.62, "Alice", align="left", weight="bold", size=7.4)
    label(ax, 1.65, 45.70, "Eve", align="left", weight="bold", size=7.4)
    label(ax, result_x, 4.62, "Bob", align="left", weight="bold", size=7.4)
    for y, name in zip((c, a, b, e), ("C", "A", "B", "E")):
        label(ax, 2.15, y, "$" + name + "$", align="left", size=8.0)
    label(ax, 7.25, c, r"$|\psi\rangle$", align="left", size=7.5)
    label(ax, 7.25, e, r"$|0\rangle_E$", align="left", size=7.5)

    # Entanglement is marked before the travelling qubit meets the SWAP.
    pair_x = 17.30
    stroke(ax, [(pair_x, a), (pair_x, b)], EDGE, 0.65)
    label(ax, pair_x - 2.1, (a + b) / 2, r"$|\Phi^{+}\rangle_{AB}$",
          align="right", size=7.4)
    stroke(ax, [(14.55, c), (hadamard - 3.40, c)])
    stroke(ax, [(hadamard + 3.40, c), (readout - 3.35, c)])
    stroke(ax, [(14.55, a), (readout - 3.35, a)])
    arrow(ax, [(14.55, b), (result_x - 1.15, b)], INK)
    stroke(ax, [(15.05, e), (fork, e)])
    for y in (a, b):
        dot(ax, pair_x, y, 0.84, WHITE, EDGE)

    label(ax, swap, 28.30, "SWAP", weight="bold", size=6.65)
    stroke(ax, [(swap, b), (swap, e)])
    for y in (b, e):
        for sign in (-1, 1):
            stroke(ax, [(swap - 1.25, y - sign * 1.25),
                        (swap + 1.25, y + sign * 1.25)], width=1.12)
    label(ax, 35.65, 29.40, r"dummy $|0\rangle$", align="left", size=6.65)
    label(ax, 35.65, 46.50, "Bob’s half", align="left", size=6.65)

    label(ax, 53.83, 4.48, r"Bell measurement on $(C,A)$", size=6.65)
    stroke(ax, [(control, c), (control, a)])
    dot(ax, control, c, 0.73, INK)
    dot(ax, control, a, 1.53, WHITE, INK, 0.82)
    stroke(ax, [(control - 1.53, a), (control + 1.53, a)], layer=5)
    stroke(ax, [(control, a - 1.53), (control, a + 1.53)], layer=5)
    box(ax, hadamard - 3.40, c - 2.60, hadamard + 3.40, c + 2.60)
    label(ax, hadamard, c, r"$H$", size=7.8)
    for y in (c, a):
        meter(ax, readout, y)

    # Both originals stop at their meters. Only classical bits enter the channel.
    join, channel_left, channel_right = 81.85, 86.90, 119.70
    meter_out = readout + 3.35
    stroke(ax, [(meter_out, a), (join, a), (join, c)], BLUE, style=DASHED)
    arrow(ax, [(meter_out, c), (channel_left, c)], BLUE, DASHED)
    dot(ax, join, c, 0.47, BLUE, width=0.3)
    for y, bit in ((c, r"$M_2$"), (a, r"$M_1$")):
        label(ax, 76.30, y - 2.46, bit, color=BLUE, size=6.9)
    box(ax, channel_left, c - 3.85, channel_right, c + 3.85,
        edge=BLUE, fill=BLUE_FILL, width=0.9)
    label(ax, (channel_left + channel_right) / 2, c, "PQC-protected channel")
    arrow(ax, [(channel_right, c), (result_x - 1.15, c)], BLUE, DASHED)
    label(ax, result_x, c, r"decrypt $\to (M_1,M_2)$", align="left")
    label(ax, result_x, b, r"dummy $|0\rangle$", align="left")
    label(ax, result_x, b + 3.72, r"cannot recover $|\psi\rangle$",
          align="left", size=6.65)

    # Eve taps the ciphertext. A single bit bus supplies all later decisions.
    crypt_top, crypt_bottom = 19.15, 25.47
    dot(ax, bits, c, 0.48, BLUE, width=0.3)
    arrow(ax, [(bits, c), (bits, crypt_top)], BLUE, DASHED)
    label(ax, bits - 1.95, 16.88, "Eve records ciphertext", align="right",
          color=BLUE, size=6.55)
    box(ax, bits - 15.2, crypt_top, bits + 15.2, crypt_bottom, edge=BLUE)
    label(ax, bits, (crypt_top + crypt_bottom) / 2, "lattice cryptanalysis")
    label(ax, bits + 1.85, 28.66, r"$(M_1,M_2)$ after $t$", align="left",
          color=BLUE, size=6.65)
    bus_y = 37.97
    # Interrupt the dashed bus at each unrelated solid wire; a dot denotes a join.
    stroke(ax, [(bits, crypt_bottom), (bits, b - 1.14)], BLUE, style=DASHED)
    stroke(ax, [(bits, b + 1.14), (bits, store - 1.14)], BLUE, style=DASHED)
    for gate_x in (x_gate, z_gate):
        arrow(ax, [(bits, bus_y), (gate_x, bus_y), (gate_x, mem_top)],
              BLUE, DASHED)
    dot(ax, bits, bus_y, 0.47, BLUE, width=0.3)
    arrow(ax, [(bits, store + 1.14), (bits, measure - 3.08)], BLUE, DASHED)

    # The two paths are alternatives for the same intercepted qubit.
    for y in (store, measure):
        stroke(ax, [(fork, e), (fork_end, y), (mem_left, y)])
    label(ax, 49.20, e, "or", size=6.55, color=EDGE)
    label(ax, mem_left, 38.63, "store", align="left", weight="bold",
          color=VERMILION)
    box(ax, mem_left, mem_top, mem_right, mem_bottom,
        edge=VERMILION, width=0.95)
    label(ax, (mem_left + mem_right) / 2, store,
          r"quantum memory, $T^{E}_{\mathrm{coh}}$")
    # A duration bracket shares its exact endpoints with the memory.
    bracket_y = 50.35
    center = (mem_left + mem_right) / 2
    stroke(ax, [(mem_left, bracket_y - 1.12), (mem_left, bracket_y),
                (center - 10.0, bracket_y)], VERMILION, 0.61)
    stroke(ax, [(center + 10.0, bracket_y), (mem_right, bracket_y),
                (mem_right, bracket_y - 1.12)], VERMILION, 0.61)
    label(ax, center, bracket_y, r"decay during $t$", size=6.6)

    gate_half_width = 4.45
    stroke(ax, [(mem_right, store), (x_gate - gate_half_width, store)])
    stroke(ax, [(x_gate + gate_half_width, store),
                (z_gate - gate_half_width, store)])
    for gate_x, gate_label in ((x_gate, r"$X^{M_1}$"), (z_gate, r"$Z^{M_2}$")):
        box(ax, gate_x - gate_half_width, mem_top,
            gate_x + gate_half_width, mem_bottom)
        label(ax, gate_x, store, gate_label, size=7.65)
    arrow(ax, [(z_gate + gate_half_width, store), (result_x - 1.15, store)], INK)
    label(ax, result_x, store, r"copy of $|\psi\rangle$", align="left")
    label(ax, result_x, store + 4.00,
          r"$F=(1+e^{-t/T^{E}_{\mathrm{coh}}})/2$", align="left", size=7.1)

    label(ax, mem_left, measure - 5.0, "measure at once", align="left",
          weight="bold", color=GREEN)
    meter(ax, record_meter, measure, edge=GREEN)
    record_start = record_meter + 3.35
    arrow(ax, [(record_start, measure), (relabel_left, measure)], GREEN, DASHED)
    label(ax, (record_start + relabel_left) / 2, measure + 2.85,
          "record, no decay", size=6.75)
    box(ax, relabel_left, measure - 3.08, relabel_right, measure + 3.08,
        edge=GREEN, width=0.9)
    label(ax, (relabel_left + relabel_right) / 2, measure,
          r"relabel with $(M_1,M_2)$", size=6.85)
    arrow(ax, [(relabel_right, measure), (result_x - 1.15, measure)], GREEN, DASHED)
    label(ax, result_x, measure, "copy from record", align="left")
    label(ax, result_x, measure + 3.65, r"$F=2/3$ at any $t$", align="left")


def main():
    palette = scifig.validate_palette([BLUE, VERMILION, GREEN])
    if not palette["pass"]:
        raise ValueError("The three categorical circuit inks failed validation.")

    W, H = scifig.setup(width=17.9, height_cm=6.45, base_pt=7.0)
    fig = plt.figure(figsize=(W, H))
    fig.set_layout_engine("none")
    # scifig.save crops tightly and adds 0.02 in on every side. Insetting
    # this full-canvas axes by that amount preserves the exact printed size.
    pad = 0.02
    inset_mm = 25.4 * pad
    ax = fig.add_axes((pad / W, pad / H, 1 - 2 * pad / W, 1 - 2 * pad / H))
    ax.set_xlim(inset_mm, 179.0 - inset_mm)
    ax.set_ylim(64.5 - inset_mm, inset_mm)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_axis_off()
    draw_circuit(ax)

    report = scifig.audit(fig, target_width=17.9)
    failures = [message for level, message in report if level == "FAIL"]
    if failures:
        raise ValueError("\n".join(failures))
    scifig.save(fig, os.path.join(HERE, "fig4_attack"))
    plt.close(fig)


if __name__ == "__main__":
    main()
