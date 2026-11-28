"""FIGURE BRIEF

Message: Alice's Bell measurement gives two correction bits that cross a
PQC-protected channel while Bob stores the qubit, then uses both bits to
recover the input state.
Reader's first glance should land on: the blue channel between Alice's two
measurement meters and Bob's two correction gates.
Form: left-to-right quantum circuit at final print size.
Panels: one unlettered schematic.
Encoding table (variable -> channel -> levels):
    system type -> stroke -> solid charcoal qubit, dashed blue classical bit
    entanglement -> shared grey source -> one output to Alice, one to Bob
    channel protection -> blue outlined, tinted region -> ciphertext in transit
    outcome identity -> rail and destination -> upper M2 to Z, lower M1 to X
Curves per panel: zero data curves. The strokes are circuit connections.
Legend: three samples below the circuit, for a qubit, correction bits and the
protected channel.
Target width: 17.9 cm. Height: 5.2 cm.
Palette (and validator result): inks in drawing order are #B5B5B5, #DCE9F5,
#0072B2, #222222 and #555555, on white paper. Measured minimum OKLab distances
(x100): normal 15.5, protan 15.7, deutan 14.5 and tritan 13.9 (PASS).
The pairwise thresholds are the helper defaults. The allowed lightness range
is 0.24-0.94 with a 0.06 minimum difference from paper to accommodate the
specified near-black wire and pale tint. The channel also has a blue outline.
What could be misread, and how the figure prevents it: each Alice qubit ends
at a meter. A separate dashed path runs from that meter to exactly one Pauli
gate. The two ciphertext callouts originate on the protected region. The
grey source encloses the full Bell-state expression and feeds both qubits.
The Pauli labels are positioned by the visible extent of each base and exponent.
Sources of numbers: the Bell-state normalization, measurement-bit convention
and conditional Pauli operators follow the paper. There are no data values.
Audit status: the final render passes scifig.audit with 0 FAIL and 0 WARN.

Prepared on 2026-11-28 from the authors' brief. Run from any directory: writes
fig1_protocol.pdf and fig1_protocol.png next to this script and prints the audit of the
rendered figure.
"""

import numpy as np
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools"))   # scifig.py


# All geometry is in typographic points at the final printed size.
PAPER = "#FFFFFF"
BELL_GREY = "#B5B5B5"
CHANNEL_TINT = "#DCE9F5"
CLASSICAL = "#0072B2"
QUANTUM = "#222222"
GATE_EDGE = "#555555"
WIRE_WIDTH = 0.9
DASHES = (4.2, 2.6)


class CircuitDrawing:
    """Draw circuit primitives in a Matplotlib axes with equal physical units."""

    def __init__(self, ax):
        from matplotlib import patches
        from matplotlib.path import Path as MplPath

        self.ax = ax
        self.patches = patches
        self.path = MplPath

    def line(self, points, color, width=WIRE_WIDTH, dashes=None):
        path = self.path(np.asarray(points, dtype=float))
        stroke = self.patches.PathPatch(
            path, fill=False, edgecolor=color, linewidth=width,
            linestyle=(0, dashes) if dashes else "solid",
            capstyle="butt", joinstyle="round",
        )
        self.ax.add_patch(stroke)

    def box(self, left, bottom, width, height, radius, fill=None, edge=None,
            line_width=0.9):
        box = self.patches.FancyBboxPatch(
            (left, bottom), width, height,
            boxstyle=f"round,pad=0,rounding_size={radius}",
            facecolor=fill or "none", edgecolor=edge or "none",
            linewidth=line_width,
        )
        self.ax.add_patch(box)

    def circle(self, x, y, radius, fill=None, edge=None, line_width=0.9):
        self.ax.add_patch(self.patches.Circle(
            (x, y), radius, facecolor=fill or "none", edgecolor=edge or "none",
            linewidth=line_width,
        ))

    def polygon(self, points, fill):
        self.ax.add_patch(self.patches.Polygon(
            points, closed=True, facecolor=fill, edgecolor="none",
        ))

    def arc(self, x, y, width, height, start, end, color, line_width):
        self.ax.add_patch(self.patches.Arc(
            (x, y), width=width, height=height, theta1=start, theta2=end,
            linewidth=line_width, edgecolor=color, capstyle="round",
        ))

    def label(self, x, y, value, size=7.0, color=QUANTUM, align="center",
              weight="normal"):
        self.ax.text(
            x, y, value, ha=align, va="center", fontsize=size, color=color,
            fontweight=weight, linespacing=1.05, multialignment=align,
        )


def arrow(drawing, points, color, dashed=False, head_length=4.2,
          head_width=4.1):
    """Finish the stroke inside its filled arrowhead, exactly at the port."""
    tip = np.asarray(points[-1], dtype=float)
    direction = tip - np.asarray(points[-2], dtype=float)
    direction /= np.linalg.norm(direction)
    base = tip - head_length * direction
    normal = np.array([-direction[1], direction[0]])
    end = base + 0.65 * direction
    drawing.line([*points[:-1], end], color, dashes=DASHES if dashed else None)
    drawing.polygon(
        [tip, base + head_width / 2 * normal, base - head_width / 2 * normal],
        color,
    )


def meter(drawing, x, y, width, height):
    drawing.box(x - width / 2, y - height / 2, width, height, 2.0,
                edge=GATE_EDGE)
    drawing.arc(x, y - 2.5, 11.0, 9.7, 12.0, 168.0, QUANTUM, 0.85)
    drawing.line([(x - 0.7, y - 2.7), (x + 3.9, y + 3.6)], QUANTUM, 0.9)
    drawing.circle(x - 0.7, y - 2.7, 0.80, fill=QUANTUM)


def gate(drawing, x, y, width, height, value, size, label_y_offset=0.0):
    drawing.box(x - width / 2, y - height / 2, width, height, 2.0,
                edge=GATE_EDGE)
    drawing.label(x, y + label_y_offset, value, size=size)


def draw_protocol(drawing):
    top, middle, bob = 110.5, 81.0, 35.5
    source_x, cnot_x, h_x, meter_x = 67.5, 132.0, 160.5, 192.0
    source_bottom, source_top = 44.3, 72.3
    meter_w, alice_gate_h = 19.0, 15.6
    meter_in, meter_out = meter_x - meter_w / 2, meter_x + meter_w / 2
    h_w = 18.0
    memory_x, memory_w = 283.0, 80.0
    x_gate, z_gate, pauli_w, bob_gate_h = 360.0, 400.0, 28.0, 18.0

    # The two source ports are on opposite sides of the same prepared state.
    drawing.box(13.0, source_bottom, 109.0, source_top - source_bottom, 2.7,
                fill=BELL_GREY)
    drawing.box(233.0, 71.5, 105.0, 49.0, 3.0, fill=CHANNEL_TINT,
                edge=CLASSICAL, line_width=0.95)

    drawing.line([(55.0, top), (h_x - h_w / 2, top)], QUANTUM)
    drawing.line([(h_x + h_w / 2, top), (meter_in, top)], QUANTUM)
    drawing.line([(source_x, source_top), (source_x, middle), (meter_in, middle)],
                 QUANTUM)
    drawing.line([(source_x, source_bottom), (source_x, bob),
                  (memory_x - memory_w / 2, bob)], QUANTUM)

    # The horizontal rail supplies the horizontal stroke of the CNOT target.
    target_r = 4.5
    drawing.line([(cnot_x, top), (cnot_x, middle - target_r)], QUANTUM)
    drawing.circle(cnot_x, middle, target_r, edge=QUANTUM)
    drawing.circle(cnot_x, top, 2.2, fill=QUANTUM)
    gate(drawing, h_x, top, h_w, alice_gate_h, r"$H$", 10.4)
    meter(drawing, meter_x, top, meter_w, alice_gate_h)
    meter(drawing, meter_x, middle, meter_w, alice_gate_h)

    # Only classical edges leave the meters. The upper path drops last.
    for rail, destination in ((top, z_gate), (middle, x_gate)):
        arrow(drawing, [(meter_out, rail), (destination, rail),
                        (destination, bob + bob_gate_h / 2)],
              CLASSICAL, dashed=True)

    for start, end in (((324.0, 120.5), (344.0, 132.6)),
                       ((338.0, 115.7), (358.0, 127.8))):
        arrow(drawing, [start, end], CLASSICAL, dashed=True,
              head_length=3.6, head_width=3.5)

    # Gaps are real gaps in the wire. The unpainted gate interiors show paper.
    drawing.line([(memory_x + memory_w / 2, bob),
                  (x_gate - pauli_w / 2, bob)], QUANTUM)
    drawing.line([(x_gate + pauli_w / 2, bob),
                  (z_gate - pauli_w / 2, bob)], QUANTUM)
    arrow(drawing, [(z_gate + pauli_w / 2, bob), (439.0, bob)], QUANTUM)
    gate(drawing, memory_x, bob, memory_w, bob_gate_h, "quantum memory", 7.7)
    # Center the visible ink of each superscripted label in the gate.
    for center, operator in ((x_gate, r"$X^{M_1}$"), (z_gate, r"$Z^{M_2}$")):
        gate(drawing, center, bob, pauli_w, bob_gate_h, operator, 12.3,
             label_y_offset=-2.2)

    drawing.label(7.0, top, "Alice", size=9.0, align="left", weight="bold")
    drawing.label(7.0, bob, "Bob", size=9.0, align="left", weight="bold")
    drawing.label(45.2, top, r"$|\psi\rangle$", size=9.8)
    drawing.label(source_x, source_top - 7.1, "pre-shared Bell pair", size=7.4)
    drawing.label(source_x, source_bottom + 9.2,
                  r"$|\beta_{00}\rangle=(|00\rangle+|11\rangle)/\sqrt{2}$",
                  size=8.6)
    drawing.label(162.0, 130.7, "Bell measurement", size=7.6)
    drawing.label(216.5, top + 7.8, r"$M_2$", size=8.6, color=CLASSICAL)
    drawing.label(216.5, middle + 7.8, r"$M_1$", size=8.6, color=CLASSICAL)
    drawing.label(285.5, 96.0, "PQC-protected\nclassical channel", size=8.35)
    drawing.label(363.2, 131.0, "eavesdropper sees only ciphertext",
                  size=7.4, align="left")
    drawing.label(443.5, bob, r"recovered $|\psi\rangle$", size=7.8, align="left")


def draw_legend(drawing):
    y = 9.0
    drawing.line([(67.0, y), (84.5, y)], QUANTUM)
    drawing.label(90.0, y, "quantum system", size=7.0, align="left")
    drawing.line([(166.0, y), (184.0, y)], CLASSICAL, dashes=DASHES)
    drawing.label(189.5, y, "classical bits", size=7.0, align="left")
    drawing.label(238.5, y, r"$(M_1,M_2)$", size=8.6, align="left")
    drawing.box(289.5, y - 3.4, 14.0, 6.8, 1.2,
                fill=CHANNEL_TINT, edge=CLASSICAL, line_width=0.85)
    drawing.label(309.0, y, "PQC-protected classical channel",
                  size=7.0, align="left")


def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import scifig

    # White is the substrate under all the ink, including inside the gates.
    palette = scifig.validate_palette(
        [BELL_GREY, CHANNEL_TINT, CLASSICAL, QUANTUM, GATE_EDGE],
        background=PAPER, lightness=(0.24, 0.94), min_bg_contrast=0.06,
    )
    if not palette["pass"]:
        raise ValueError("The specified drawing palette failed validation.")

    W, H = scifig.setup(width=17.9, height_cm=5.2, base_pt=7.0)
    fig = plt.figure(figsize=(W, H))
    fig.set_layout_engine("none")
    fig.set_facecolor(PAPER)

    # scifig.save adds 0.02 inches around the tight axes. Reserve that margin
    # inside the requested dimensions so the exported page is also 17.9 cm.
    pad = 0.02
    ax = fig.add_axes([pad / W, pad / H, 1 - 2 * pad / W, 1 - 2 * pad / H])
    ax.set(xlim=(72 * pad, 72 * (W - pad)), ylim=(72 * pad, 72 * (H - pad)))
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_aspect("equal")
    ax.set_axis_off()
    drawing = CircuitDrawing(ax)
    draw_protocol(drawing)
    draw_legend(drawing)
    report = scifig.audit(fig, target_width=17.9)
    if any(level == "FAIL" for level, _ in report):
        raise ValueError("The figure failed its pre-export audit.")
    scifig.save(fig, os.path.join(HERE, "fig1_protocol"))
    plt.close(fig)


if __name__ == "__main__":
    main()
