# -*- coding: utf-8 -*-
"""fig2_overview.py -- Fig. 2: overview of the protocol, the specified joint attack and partial leakage.

FIGURE BRIEF
Message (one sentence a referee should take away): the PQC-protected correction channel leaves Eve one deadline,
  her own memory lifetime: storing the intercepted qubit beats measuring it at once only until T_coh^E ln 3, while on the
  receiver's side the PQC term eats into the same kind of memory budget and sets the reach; when the two bits leak one
  at a time (panel D), one bit lifts the fidelity of Eve's copy from 1/2 only to about the 2/3 of a classical record,
  and she needs both bits to exceed it.
Reader's first glance should land on: panel B, the decaying stored-copy fidelity crossing the flat 2/3 line at T ln 3.
Form: A = schematic (protocol + the two ways Eve can use the intercepted qubit); B = two curves + baseline on linear axes
  (closed forms of the paper, dimensionless time); C = stacked horizontal bars to scale (a time budget, starts at zero);
  D = schematic: the four knowledge classes K with the fidelity of Eve's copy (key), and one small diagram per leakage
  model showing which transitions between classes that model allows (small multiples; the time curves are Fig. 7).
Panels: A (full width, schematic), B and C (middle row, independent axes), D (bottom row, full width, schematic).
  The key of D shows the fidelity of Eve's copy rather than the Holevo information chi_K: panels B and D then speak
  of the same quantity ("fidelity of Eve's copy"), and D needs no fixed input state.
Encoding table:
  Eve stores the qubit (P_SWAP of Fig. 5)   -> vermilion #D55E00 (same entity colour as Fig. 5)   -> A, B
  Eve measures at once (classical record)   -> bluish green #009E73 (new entity)                  -> A, B
  classical side (bits, ciphertext, PQC)    -> blue #0072B2 (ML-KEM-768 colour of Fig. 3)         -> A, C, D (a leaked
                                               correction bit moves Eve to the next knowledge class: blue arrows)
  references (baseline 1/2, no PQC)         -> grey #B5B5B5                                       -> B, C; in D the
                                               classes a model never reaches are grey and dotted
  quantum carrier (Bell pair, fibre)        -> near-black, solid; classical messages dashed (as in Fig. 1)
Curves per panel: B 3 (two series + baseline); C 2 bars of 2 segments; D none (schematic).
Legend: one compact legend in B and one in C, in empty regions; direct annotations only for T ln 3, the crossing values,
  49.8 us / 0.108 us and the four distances; in D the fidelities are written in the key boxes.
Target width: 17.9 cm = the two-column text width (printed 1:1; Nature double column 18 cm); final font >= 6 pt.
Palette: Okabe-Ito blue, vermilion, bluish green + baseline grey; validator result printed at run time (must PASS).
What could be misread, and how the figure prevents it:
  - "memory always helps Eve": B shows the flat 2/3 line of the immediate measurement and shades only t < T ln 3.
  - B's time axis is in units of T_coh^E (any memory), not seconds: axis label says so; no fitted parameters are used.
  - C is to scale and starts at zero; the no-PQC fixed term (0.108 us) is invisible at this scale and is labelled.
  - the stored-state gain threshold (Proposition 1) is a different, later time (21.5 T for eps = 2^-32): stated as a
    note at the right edge of B, not drawn as a second crossing.
  - D's arrows are the transitions a model allows, not time curves (no axes, no shapes that could pass for time
    curves; the old panel's curve icons had wrong shapes); the fidelities hold at one damping value, written in the
    panel and the caption, which also gives the values without damping (1/2, 2/3, 2/3, 1).
  - "the numbers in D are what Fig. 7 plots": they are not (Fig. 7 plots E[chi(t)] and the overlap F(t) at a fixed
    input); the panel header no longer carries a formula for a time curve, and the caption points to Fig. 7 only for
    the leakage models.
Sources of numbers: B closed forms (1+exp(-x))/2, 2/3, 1/2, ln 3, ln(1/(2 eps)); C Table I (T_fixed: ML-KEM-768 fast
  49.8 us, no PQC 0.108 us) and Table II (d_max 95.0 / 17.3 km and 100.0 / 22.3 km; heralded pair,
  Bob stores his qubit for T_fixed + 2d/v_fiber), v_fiber = 2e5 km/s, F* = 0.90;
  D the Haar-averaged reconstruction fidelity of the paper (Eq. Fbar-K: 1/2, 2/3 - g/6, 1/2 + sqrt(1-g)/6,
  2/3 - g/6 + sqrt(1-g)/3) at gamma = 0.3, checked below against a direct density-matrix calculation, against the
  limits 1/2, 2/3, 2/3, 1 at gamma = 0 and against (2 F_e + 1)/3 with F_e = (1 + sqrt(1-g))^2/4 quoted in the text.
No AI-generated imagery: every element is drawn by this script from the paper's own quantities.

PANEL D AS A PLOT (the default; the figure is then 14.5 cm high)
Brief of the plot, which
replaces the box key described above (the boxes remain available with --boxes):
Message: Eve needs both correction bits. With none she can only guess (1/2); with one she has at most a classical
  record (2/3); only with both does her copy become good (0.90 with the damped pair, 1 without damping).
First glance should land on: three columns at or below the green 2/3 line and one column far above it.
Form: a small dot plot on the fidelity scale of panel B (same axis label, same ticks 1/2, 2/3, 1) with the four
  knowledge classes as categories; dots, not bars, because the scale does not start at zero. The four model diagrams
  stay to the right (the text refers to them), slightly narrower.
Encoding: damping of the Bell pair -> marker fill (open = none, filled = gamma 0.3), one neutral colour; the 2/3 level
  -> the green of "measure at once" in panel B (the same entity: a classical record); the 1/2 level -> the baseline grey
  of panel B. Four series in the legend; the four values of the damped pair are written at the dots.
What could be misread: "the dots are a time course" -> categorical axis with words and the set symbols, no connecting
  line; "0.62 and 0.64 are different outcomes of interest" -> both lie under the green line, which is the point.

PANEL D, THE FOUR MODELS AS LADDERS (the default)
Message: unchanged, and written next to the panel letter ("Eve needs both correction bits to beat a classical record").
Form: the four model sketches stand on the fidelity scale of the dot plot (none on the 1/2 line, bit 1 and bit 2 on
  the 2/3 line, both at 1), so the two reference lines run through the whole panel; blue arrows are the steps a model
  allows, dotted boxes the classes it never reaches; a plain cue stands under each model name.
Legend of the sketches: a key of three entries on the line of the panel letter,
  "box level = (open circle) (no damping)", "(blue arrow) allowed leakage step", "(dotted box) never alone". The plot
  keeps its own legend of four entries.
What could be misread, and how the panel prevents it:
  - "the 'both' box at 1 holds with damping too" (the damped value is 0.896) -> first entry of the key, with the
    marker and the words of the plot's legend; the caption says the same.
  - "a dotted box is a state like the others, or an optional one" -> third entry of the key (the caption: "the
    classes it never reaches (dotted)"); the dotted boxes are a mid grey that can be read, not the light grey of
    the reference lines.
  - "a dotted 'bit 2' means that bit 2 never leaks" -> a box is what Eve knows, so the key says "never alone", and
    the cue of the sequential model reads "bit 1, then bit 2".
  - "the arrow of the key is a 'therefore' between two phrases" -> it is slanted and blue like the arrows of the
    sketches, and the gaps between entries are more than four times the gap between a handle and its label.
  Not done, with the reason: "bit 1 only" / "bit 2 only" in ticks and boxes (measured: 0.99 cm at
  6 pt on a tick pitch of 1.02 cm, so the tick labels would touch, and a pair of such boxes would take nine tenths
  of the width of one sketch); direct labels on the two reference lines in place of their legend entries (a
  conventional legend is kept).
"""
import math, os, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Arc, Patch, Circle
from matplotlib.lines import Line2D
from matplotlib.collections import LineCollection

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(HERE)), "tools"))   # scifig.py
import scifig
BLUE, VERM, GREEN = scifig.OKABE_ITO[0], scifig.OKABE_ITO[1], scifig.OKABE_ITO[2]
GREY, DARK, TXT = "#B5B5B5", "#555555", "#222222"   # lighter than BASELINE_GREY: #8C8C8C fails against green under CVD
LIGHT = "#E3E3E3"
# Dotted boxes of the ladders (classes a model never reaches): a mid grey, darker than the grey of the
# reference lines, so that their text can be read. The class is told by the
# dotted outline and by the key above the sketches; the grey tone carries no meaning of its own, so it is not one of
# the palette colours validated below.
DOT = "#767676"
res = scifig.validate_palette([BLUE, VERM, GREEN, GREY])
assert res["pass"], "palette fails"

# Panel D: "levels" (dot plot on the fidelity scale of panel B) is the figure of the manuscript.
# "--boxes" draws the earlier form, four boxes with numbers, into fig2_overview_boxes.*;
# it never overwrites the figure that the build copies (fig2_overview.pdf).
D_FORM = "boxes" if "--boxes" in sys.argv else "levels"
# The four model sketches
# are drawn as ladders on the fidelity scale of the dot plot, so that the two reference lines run through the whole
# panel. "--diamond" draws the form before that (dot plot plus four separate diamond sketches) into
# fig2_overview_diamond.*
LADDER = D_FORM == "levels" and "--diamond" not in sys.argv
# Extra height for panel D (cm). The approved draft used 0.6; with it the figure pushed the heading "Results" off its
# page and left the right column of that page almost empty, so the plot is fitted into the old height instead (one
# line of tick labels instead of two) and the figure keeps its 13.9 cm.
DY = 0.0
OUT_NAME = "fig2_overview" if LADDER else ("fig2_overview_diamond" if D_FORM == "levels" else "fig2_overview_boxes")
HT = 13.9 + DY             # cm; rows (DY = 0): A 8.9-13.8, B/C axes 4.75-8.3, D 0.05-3.45
W, H = scifig.setup(width=17.9, height_cm=HT, base_pt=7.0)   # the two-column text width: printed at 1:1
fig = plt.figure(figsize=(W, H))
FS, FA = 7.0, 6.5          # base text, annotations
LW = 1.2

# ---------- quantities ----------
LN3 = math.log(3.0)
EPS = 2.0 ** -32
T_UP = math.log(1 / (2 * EPS))                       # 21.49 (units of T_coh^E)
TB_US = 1000.0                                       # receiver reference lifetime 1 ms
F_STAR = 0.90
USABLE = math.log(1 / (2 * F_STAR - 1)) * TB_US      # 223.1 us
TF = {"ML-KEM-768": 49.8, "no PQC": 0.108}          # Table I, fast implementation
DIST = {"ML-KEM-768": (95.0, 17.3), "no PQC": (100.0, 22.3)}    # Table II (hard cutoff, F* = 0.90), km; heralded pair
for k, tf in TF.items():                            # the distances follow from the budget, v = 0.2 km/us, and the herald
    # and the bits both cross the fiber (storage T_fixed + 2d/v_fiber): d = 0.1 km/us x (budget - T_fixed)
    assert abs(0.1 * (TB_US - tf) - DIST[k][0]) < 0.06 and abs(0.1 * (USABLE - tf) - DIST[k][1]) < 0.06, k

# ---------- panel A: schematic (data units = cm) ----------
axA = fig.add_axes([0.022, (8.9 + DY) / HT, 0.975, 4.9 / HT])
AW, AH = 18.2, 4.95
axA.set_xlim(0, AW); axA.set_ylim(0, AH); axA.set_aspect("equal"); axA.axis("off")


def box(x0, y0, x1, y1, ec, fc="white", lw=0.8, ls="-", r=0.08, z=2, alpha=1.0):
    p = FancyBboxPatch((x0, y0), x1 - x0, y1 - y0, boxstyle="round,pad=0,rounding_size=%g" % r,
                       ec=ec, fc=fc, lw=lw, ls=ls, zorder=z, alpha=alpha)
    axA.add_patch(p)
    return p


def line(xs, ys, c=TXT, lw=0.9, ls="-", z=3):
    # schematic strokes are collections, so the curve checks of the audit see only data curves
    axA.add_collection(LineCollection([list(zip(xs, ys))], colors=c, linewidths=lw, linestyles=[ls], zorder=z, capstyle="butt"))


def arrow(x0, y0, x1, y1, c=TXT, lw=0.9, ls="-", z=4):
    axA.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=z,
                 arrowprops=dict(arrowstyle="-|>", color=c, lw=lw, ls=ls, shrinkA=0, shrinkB=0, mutation_scale=7))


def txt(x, y, s, ha="left", va="center", c=TXT, size=FA, weight="normal", z=6):
    axA.text(x, y, s, ha=ha, va=va, color=c, fontsize=size, fontweight=weight, zorder=z)


def meter(xc, yc, c, w=0.62, h=0.46):
    box(xc - w / 2, yc - h / 2, xc + w / 2, yc + h / 2, ec=c, lw=0.9, z=4)
    axA.add_patch(Arc((xc, yc - 0.12), 0.40, 0.40, theta1=0, theta2=180, color=c, lw=0.8, zorder=5))
    line([xc, xc + 0.16], [yc - 0.12, yc + 0.10], c=c, lw=0.8, z=5)


Y_CL, Y_Q, Y_ST, Y_ME = 4.15, 2.85, 1.62, 0.52    # classical lane, quantum lane, Eve: store, Eve: measure
CL_LS = (0, (4, 2))                               # classical messages dashed (Fig. 1 convention)

# Alice: the Bell measurement is one joint measurement on |psi> (from the left) and her half of |Phi+> (from below);
# a single-qubit meter labelled "Bell meas." read as a measurement of |psi> alone
box(0.15, 2.3, 3.0, 4.85, ec=DARK, fc="#F4F4F4", z=1)
txt(0.32, 4.6, "Alice", weight="bold", size=FS)
BM = (0.95, 3.05, 2.9, 3.85)                      # x0, y0, x1, y1 of the measurement box
box(*BM, ec=TXT, fc="white", lw=0.9, z=3)
txt((BM[0] + BM[2]) / 2, 3.58, "Bell", ha="center")
txt((BM[0] + BM[2]) / 2, 3.31, "measurement", ha="center")
txt(0.25, 3.45, r"$|\psi\rangle$", size=FS)
arrow(0.62, 3.45, BM[0], 3.45)
axA.plot([2.13], [Y_Q], marker="o", ms=3.2, color=TXT, zorder=5)
line([2.13, 2.13], [Y_Q, BM[1]])                  # Alice's half of the pair into the measurement
txt(1.98, 2.55, r"$|\Phi^{+}\rangle$", ha="right")
line([2.13, 2.13], [BM[3], Y_CL], c=BLUE, ls=CL_LS)
arrow(2.13, Y_CL, 4.55, Y_CL, c=BLUE, ls=CL_LS)
txt(3.25, Y_CL + 0.2, r"$(M_1, M_2)$", va="bottom")

# PQC-protected classical channel
box(4.55, Y_CL - 0.42, 10.75, Y_CL + 0.42, ec=BLUE, fc=BLUE, alpha=0.10, lw=0, z=1)
box(4.55, Y_CL - 0.42, 10.75, Y_CL + 0.42, ec=BLUE, fc="none", lw=0.8, z=2)
txt(7.65, Y_CL + 0.17, "PQC-protected classical channel", ha="center", size=FS)
txt(7.65, Y_CL - 0.19, r"$(C_1, C_2)$: ML-KEM + AES-GCM", ha="center")
arrow(10.75, Y_CL, 14.85, Y_CL, c=BLUE, ls=CL_LS)

# quantum lane: Bob's half of the Bell pair, intercepted by the SWAP
line([2.13, 6.55], [Y_Q, Y_Q])
txt(3.3, Y_Q + 0.17, r"Bob's half of $|\Phi^{+}\rangle$", va="bottom")
line([6.55, 15.0], [Y_Q, Y_Q], c=GREY)
txt(7.0, Y_Q + 0.17, r"$|0\rangle$ (dummy)", va="bottom", c=DARK)
arrow(14.6, Y_Q, 15.0, Y_Q, c=GREY)

# Eve
box(4.35, 0.05, 14.45, 2.28, ec=VERM, fc=VERM, alpha=0.05, lw=0, z=0)
box(4.35, 0.05, 14.45, 2.28, ec=VERM, fc="none", lw=0.7, ls=(0, (2, 2)), z=1)
txt(4.5, 0.25, "Eve", weight="bold", size=FS, c=VERM, va="bottom")
txt(5.15, Y_ST, r"$|0\rangle_{E}$", ha="right")
line([5.2, 6.55], [Y_ST, Y_ST], c=VERM)
line([6.55, 6.55], [Y_ST, Y_Q], c=VERM, lw=0.9)
axA.plot([6.55, 6.55], [Y_ST, Y_Q], ls="none", marker="x", ms=5.5, mew=1.1, color=VERM, zorder=6)
txt(6.7, 2.03, "SWAP", c=VERM)
# store branch
line([6.55, 7.85], [Y_ST, Y_ST], c=VERM)
box(7.85, Y_ST - 0.29, 10.95, Y_ST + 0.29, ec=VERM, fc="white", lw=0.9, z=3)
txt(9.4, Y_ST, r"quantum memory, $T^{E}_{\mathrm{coh}}$", ha="center")
arrow(10.95, Y_ST, 12.85, Y_ST, c=VERM)
txt(11.9, Y_ST + 0.12, "store", ha="center", va="bottom", c=VERM)
# measure branch
line([7.25, 7.25], [Y_ST, Y_ME], c=GREEN)
line([7.25, 7.75], [Y_ME, Y_ME], c=GREEN)
meter(8.06, Y_ME, GREEN)
txt(8.5, Y_ME, "measure at once", c=TXT)
arrow(10.85, Y_ME, 12.85, Y_ME, c=GREEN, ls=CL_LS)
txt(11.85, Y_ME + 0.12, "record", ha="center", va="bottom", c=GREEN)
# lattice cryptanalysis on the recorded ciphertext
box(10.95, 3.1, 14.45, 3.68, ec=BLUE, fc="white", lw=0.8, z=3)
txt(12.7, 3.39, "Eve: lattice cryptanalysis", ha="center")
line([11.4, 11.4], [Y_CL, 3.68], c=BLUE, ls=(0, (1, 1.5)))
arrow(13.55, 3.1, 13.55, 1.93, c=BLUE, ls=CL_LS)
txt(13.42, 2.5, r"$(M_1, M_2)$ after $t$", ha="right", c=BLUE)
# use of the bits
box(12.85, 0.2, 14.25, 1.93, ec=DARK, fc="white", lw=0.8, z=3)
txt(13.55, Y_ST, "correct", ha="center")
txt(13.55, Y_ME, "relabel", ha="center")
txt(14.6, Y_ST, r"copy, $F=(1+e^{-t/T^{E}_{\mathrm{coh}}})/2$")
txt(14.6, Y_ME, r"copy, $F=2/3$ at any $t$")

# Bob
box(14.85, 2.3, 18.15, 4.85, ec=DARK, fc="#F4F4F4", z=1)
txt(15.02, 4.6, "Bob", weight="bold", size=FS)
txt(15.05, Y_CL - 0.02, r"decrypt $\to (M_1, M_2)$", va="center")
box(15.0, Y_Q - 0.26, 16.75, Y_Q + 0.26, ec=DARK, fc="white", lw=0.8, z=3)
txt(15.875, Y_Q, r"memory $T^{B}_{\mathrm{coh}}$", ha="center")
txt(15.05, Y_Q + 0.45, r"stores $\tau_0+\tau_m$", va="center", c=DARK)   # heralded pair: herald time tau_0 and wait tau_m
line([16.75, 16.9], [Y_Q, Y_Q])
box(16.9, Y_Q - 0.26, 18.02, Y_Q + 0.26, ec=DARK, fc="white", lw=0.8, z=3)
txt(17.46, Y_Q, r"$Z^{M_2}X^{M_1}$", ha="center")
arrow(17.46, Y_CL - 0.2, 17.46, Y_Q + 0.26, c=BLUE, ls=CL_LS)

# ---------- panel B: the adversary's deadline ----------
axB = fig.add_axes([0.075, (4.75 + DY) / HT, 0.37, 3.55 / HT])
x = np.linspace(0, 3.5, 600)
Fst = 0.5 * (1 + np.exp(-x))
axB.fill_between(x, 2 / 3, Fst, where=x <= LN3, color=VERM, alpha=0.14, lw=0, zorder=1)
axB.axhline(0.5, color=GREY, lw=0.8, zorder=2, label="verification baseline 1/2")
axB.axhline(2 / 3, color=GREEN, lw=LW, zorder=3, label="measure at once")
axB.plot(x, Fst, color=VERM, lw=LW, zorder=4, label="store the qubit")
axB.axvline(LN3, ymin=(0.5 - 0.43) / (1.03 - 0.43), ymax=(2 / 3 - 0.43) / (1.03 - 0.43), color=DARK, lw=0.6, ls=(0, (1.2, 1.8)), zorder=2)
axB.plot([LN3], [2 / 3], marker="o", ms=3.2, color=TXT, mec="white", mew=0.5, zorder=5)
axB.annotate(r"$t=T^{E}_{\mathrm{coh}}\ln 3$", xy=(LN3, 2 / 3), xytext=(1.0, 0.598), fontsize=FA, color=TXT,
             ha="right", va="center", arrowprops=dict(arrowstyle="-", color=DARK, lw=0.5, shrinkB=2))
axB.text(0.07, 0.70, "storing\nwins", fontsize=FA, color=TXT, ha="left", va="bottom")
axB.text(3.45, 0.465, r"stored gain $>2^{-32}$ needs $t<21.5\,T^{E}_{\mathrm{coh}}$", fontsize=FA,
         color=DARK, ha="right", va="center")   # >= 6 pt also after scaling to the 17.8 cm text width
axB.set_xlim(0, 3.5); axB.set_ylim(0.43, 1.03)
axB.set_xticks([0, 1, 2, 3]); axB.set_yticks([0.5, 2 / 3, 0.75, 1.0]); axB.set_yticklabels(["1/2", "2/3", "3/4", "1"])
axB.set_xlabel(r"time from interception to decryption, $t\,/\,T^{E}_{\mathrm{coh}}$")
axB.set_ylabel("fidelity of Eve's copy")
hB, lB = axB.get_legend_handles_labels()
order = [lB.index(k) for k in ("store the qubit", "measure at once", "verification baseline 1/2")]
axB.legend([hB[i] for i in order], [lB[i] for i in order], loc="upper right", frameon=False, fontsize=FA,
           handlelength=1.6, borderaxespad=0.3)

# ---------- panel C: the receiver's time budget, to scale ----------
axC = fig.add_axes([0.585, (4.75 + DY) / HT, 0.405, 3.55 / HT])
rows = [("no PQC", 0.0), ("ML-KEM-768", 1.0)]
for name, y in rows:
    tf = TF[name]
    axC.barh(y, tf, left=0, height=0.46, color=BLUE if name != "no PQC" else GREY, lw=0, zorder=3)
    axC.barh(y, TB_US - tf, left=tf, height=0.46, color=LIGHT, lw=0, zorder=2)
    dh, df = DIST[name]
    axC.text(USABLE - 12, y, "%.1f km" % df, fontsize=FA, color=TXT, ha="right", va="center", zorder=5)
    axC.text(TB_US - 8, y, "%.0f km" % dh, fontsize=FA, color=TXT, ha="right", va="center", zorder=5)
axC.text(TF["ML-KEM-768"] / 2, 1.3, r"49.8 $\mu$s", fontsize=FA, color=TXT, ha="left", va="bottom")
axC.text(4, 0.3, r"0.108 $\mu$s", fontsize=FA, color=TXT, ha="left", va="bottom")
axC.vlines(USABLE, -0.45, 1.58, colors=DARK, lw=0.7, linestyles=[(0, (3, 2))], zorder=4)
axC.vlines(TB_US, -0.45, 1.58, colors=DARK, lw=0.7, zorder=4)
axC.text(USABLE - 115, 1.62, r"$F^{*}=0.90$: usable 0.223 ms", fontsize=FA, color=TXT, ha="left", va="bottom")
axC.text(TB_US - 8, 1.62, r"hard cutoff $T^{B}_{\mathrm{coh}}$ = 1 ms", fontsize=FA, color=TXT, ha="right", va="bottom")
axC.set_xlim(0, 1060); axC.set_ylim(-0.45, 2.55)
axC.set_yticks([0, 1]); axC.set_yticklabels(["no PQC", "ML-KEM-768"])
axC.set_xticks([0, 200, 400, 600, 800, 1000])
axC.set_xlabel(r"time after Bob's qubit is stored ($\mu$s)")
axC.tick_params(axis="y", length=0)
axC.spines["left"].set_visible(False)
handles = [Patch(color=BLUE, lw=0), Patch(color=LIGHT, lw=0)]
axC.legend(handles, [r"$T_{\mathrm{fixed}}$ with ML-KEM-768 (fast)", r"herald + bits $2d/v_{\mathrm{fiber}}$"],
           loc="upper left", bbox_to_anchor=(0.0, 1.02), ncol=3, frameon=False, fontsize=FA, handlelength=1.2,
           columnspacing=1.0, borderaxespad=0.0)

# ---------- panel D: partial leakage, fidelity of Eve's copy with the bits she knows (data units = cm) ----------
GAMMA_D = 0.3                     # amplitude damping of Bob's half of the Bell pair, the middle value of Fig. 7


def fbar_K(g):
    """Haar-averaged fidelity of Eve's copy when she applies the correction for the bits in K (Eq. Fbar-K)."""
    s = math.sqrt(1 - g)
    return {"0": 0.5, "1": 2 / 3 - g / 6, "2": 0.5 + s / 6, "12": 2 / 3 - g / 6 + s / 3}


def fbar_K_direct(g):
    """The same four numbers from the density matrices: Bob's conditional state E_AD(s_m psi s_m^dag) with
    s_m = X^m1 Z^m2, the correction Z^m2 X^m1 restricted to the known bits, the unknown bits averaged, and the average
    over the six Pauli eigenstates (a 2-design, so the average equals the Haar average of the fidelity)."""
    X = np.array([[0, 1], [1, 0]], dtype=complex)
    Z = np.diag([1.0, -1.0]).astype(complex)
    I2 = np.eye(2, dtype=complex)
    E0 = np.diag([1.0, math.sqrt(1 - g)]).astype(complex)
    E1 = np.array([[0, math.sqrt(g)], [0, 0]], dtype=complex)
    kets = [np.array(v, dtype=complex) / np.linalg.norm(v) for v in ([1, 0], [0, 1], [1, 1], [1, -1], [1, 1j], [1, -1j])]
    out = {}
    for key, known in (("0", ()), ("1", (1,)), ("2", (2,)), ("12", (1, 2))):
        f = 0.0
        for k in kets:
            psi = np.outer(k, k.conj())
            for m1 in (0, 1):
                for m2 in (0, 1):
                    s_m = np.linalg.matrix_power(X, m1) @ np.linalg.matrix_power(Z, m2)
                    rho = s_m @ psi @ s_m.conj().T
                    rho = E0 @ rho @ E0.conj().T + E1 @ rho @ E1.conj().T
                    cor = (np.linalg.matrix_power(Z, m2) if 2 in known else I2) @ (np.linalg.matrix_power(X, m1) if 1 in known else I2)
                    rho = cor @ rho @ cor.conj().T
                    f += float(np.real(k.conj() @ rho @ k)) / 4
        out[key] = f / len(kets)
    return out


for g_chk in (0.0, 0.1, 0.3, 0.5, 0.9, 1.0):                # closed forms of the paper against the direct calculation
    cf, dr = fbar_K(g_chk), fbar_K_direct(g_chk)
    assert all(abs(cf[k] - dr[k]) < 1e-12 for k in cf), (g_chk, cf, dr)
    assert abs(cf["12"] - (2 * (1 + math.sqrt(1 - g_chk)) ** 2 / 4 + 1) / 3) < 1e-12     # (2 F_e + 1)/3 of the text
assert [round(v, 12) for v in fbar_K(0.0).values()] == [0.5, round(2 / 3, 12), round(2 / 3, 12), 1.0]   # no damping
FBAR = fbar_K(GAMMA_D)
print("Fbar_K at gamma = %.1f:" % GAMMA_D, {k: round(v, 4) for k, v in FBAR.items()})

# "holevo" draws an earlier version of the key of panel D, with the Holevo information chi_K.
D_QUANTITY = "fidelity"
A2_D = 0.6                        # input |alpha|^2 = 0.6 (alpha, beta real), used by the Holevo version only


def hbin(x):
    """h(x) of the paper: binary entropy of the eigenvalues (1 +- x)/2."""
    p = (1 + x) / 2
    return -sum(q * math.log2(q) for q in (p, 1 - p) if q > 0)


def chi_K(g, a2):
    """chi_K of the paper (Eq. chi-K) for the input alpha = sqrt(a2), beta = sqrt(1 - a2), both real."""
    b2 = 1 - a2
    a, ap = a2 + g * b2, b2 + g * a2
    r = math.sqrt(a2 * b2) * math.sqrt(1 - g)                    # r = Re(c), c = alpha beta* sqrt(1 - gamma)
    db = math.sqrt(1 - 4 * g * (1 - g) * b2 ** 2)
    da = math.sqrt(1 - 4 * g * (1 - g) * a2 ** 2)
    hd = 0.5 * (hbin(db) + hbin(da))
    return {"0": hbin(g) - hd,
            "1": 0.5 * (hbin(abs(1 - 2 * a)) - hbin(db)) + 0.5 * (hbin(abs(1 - 2 * ap)) - hbin(da)),
            "2": hbin(math.sqrt(g * g + 4 * r * r)) - hd,
            "12": 0.0}


for g_chk, v_chk in ((0.0, 1.0), (0.1, 0.832), (0.2, 0.717), (0.3, 0.620), (0.5, 0.452)):   # values quoted in the text
    assert abs(chi_K(g_chk, A2_D)["0"] - v_chk) < 6e-4, (g_chk, chi_K(g_chk, A2_D)["0"])
CHI = chi_K(GAMMA_D, A2_D)
if D_QUANTITY == "fidelity":
    KEY_VALUE = {k: "%.2f" % FBAR[k] for k in FBAR}
    KEY_TITLE = (r"fidelity of Eve's copy, $\bar{F}_K$", r"$K$: bits Eve knows, damping $\gamma=%.1f$" % GAMMA_D)
    MODELS_TITLE = r"four leakage models: the transitions each allows, with class probabilities $P_K(t)$"
else:
    KEY_VALUE = {k: ("0" if k == "12" else "%.2f" % CHI[k]) for k in CHI}
    KEY_TITLE = (r"Holevo information $\chi_K$ (bit)", r"$K$: bits Eve knows, $\gamma=%.1f$" % GAMMA_D)
    MODELS_TITLE = r"four leakage models set $P_K(t)$, and $\mathbb{E}[\chi(t)]=\sum_K P_K(t)\,\chi_K$"

DW, DH = 17.45, 3.4 + DY
axD = fig.add_axes([0.022, 0.05 / HT, DW / 17.9, DH / HT])
axD.set_xlim(0, DW); axD.set_ylim(0, DH); axD.set_aspect("equal"); axD.axis("off")
SET = {"0": r"$\varnothing$", "1": r"$\{1\}$", "2": r"$\{2\}$", "12": r"$\{1{,}2\}$"}   # {,}: no space after the comma


def dnode(cx, cy, hw, hh, key, active=True, value=None):
    ec = DARK if active else GREY
    axD.add_patch(FancyBboxPatch((cx - hw, cy - hh), 2 * hw, 2 * hh, boxstyle="round,pad=0,rounding_size=0.06",
                                 ec=ec, fc="white", lw=0.7, ls="-" if active else (0, (1.5, 1.5)), zorder=3))
    if value is None:
        axD.text(cx, cy, SET[key], ha="center", va="center", fontsize=FA, color=TXT if active else GREY, zorder=4)
    else:
        axD.text(cx, cy + 0.14, SET[key], ha="center", va="center", fontsize=FA, color=TXT, zorder=4)
        axD.text(cx, cy - 0.15, value, ha="center", va="center", fontsize=FA, color=TXT, zorder=4)


def dedge(p, q, hw, hh, c, lw=0.8):
    """arrow from the border of box p to the border of box q (both boxes of half size hw x hh)."""
    (x0, y0), (x1, y1) = p, q
    dx, dy = x1 - x0, y1 - y0
    t = min(hw / abs(dx) if dx else 1e9, hh / abs(dy) if dy else 1e9)
    axD.annotate("", xy=(x1 - t * dx, y1 - t * dy), xytext=(x0 + t * dx, y0 + t * dy), zorder=2,
                 arrowprops=dict(arrowstyle="-|>", color=c, lw=lw, shrinkA=1.0, shrinkB=1.0, mutation_scale=6))


ALL = [("0", "1"), ("0", "2"), ("1", "12"), ("2", "12"), ("0", "12")]
# the four leakage models: the transitions each allows and the classes it reaches
MODELS = [("independent", ALL[:4], {"0", "1", "2", "12"}),
          ("sequential", [("0", "1"), ("1", "12")], {"0", "1", "12"}),
          ("burst", [("0", "12")], {"0", "12"}),
          ("correlated", ALL, {"0", "1", "2", "12"})]
# key: the four knowledge classes with the fidelity of Eve's copy; grey arrows = every transition a leakage model can use
if D_FORM == "boxes":
    KP = {"0": (0.75, 1.37), "1": (2.45, 2.27), "2": (2.45, 0.47), "12": (4.15, 1.37)}
    KHW, KHH = 0.45, 0.31
    for a_, b_ in ALL:
        dedge(KP[a_], KP[b_], KHW, KHH, GREY)
    for k, (cx, cy) in KP.items():
        dnode(cx, cy, KHW, KHH, k, value=KEY_VALUE[k])
    axD.text(2.45, 3.25, KEY_TITLE[0], ha="center", va="center", fontsize=FA, color=TXT)
    axD.text(2.45, 2.92, KEY_TITLE[1], ha="center", va="center", fontsize=FA, color=TXT)
    X_DIV, M_X0, M_STEP, M_OFF, M_Y = 5.0, 6.62, 3.14, 0.95, 0.0
    MHW, MHH = 0.40, 0.17
else:
    # the key as a dot plot on the fidelity scale of panel B (same label and ticks)
    K_BOT = 0.86                                          # cm below the axes: one line of tick labels and the axis label
    K_TOP = 0.27 if LADDER else 0.2                       # cm above the axes; the ladder form has a line of text there
    axK = fig.add_axes([1.72 / 17.9, K_BOT / HT, 4.3 / 17.9, (DH - K_BOT - K_TOP) / HT])
    cats = ["0", "1", "2", "12"]
    xs = np.arange(4.0)
    F_IDEAL = fbar_K(0.0)
    axK.axhline(0.5, color=GREY, lw=0.8, zorder=2, label="blind guess")
    axK.axhline(2 / 3, color=GREEN, lw=LW, zorder=3, label="classical record")
    axK.plot(xs - 0.15, [F_IDEAL[c] for c in cats], ls="none", marker="o", ms=4.4, mfc="white", mec=TXT, mew=0.9,
             zorder=5, label="no damping")
    axK.plot(xs + 0.15, [FBAR[c] for c in cats], ls="none", marker="o", ms=4.4, mfc=TXT, mec=TXT, mew=0.9,
             zorder=6, label=r"damping $\gamma=%.1f$" % GAMMA_D)
    for x_, c in zip(xs, cats):
        above = c == "0"                                  # the first value sits on the baseline: write it above the dot
        # three decimals in the ladder form: "0.90" would read like Bob's target F* = 0.90 of panel C
        axK.annotate(("%.3f" if LADDER else "%.2f") % FBAR[c], xy=(x_ + 0.15, FBAR[c]), xytext=(0, 7.5 if above else -7.5),
                     textcoords="offset points", fontsize=FA, color=TXT, ha="center", va="center", zorder=7)
    axK.set_xlim(-0.6, 3.6); axK.set_ylim(0.44, 1.06)
    axK.set_xticks(xs)
    axK.set_xticklabels(["none", "bit 1", "bit 2", "both"])
    axK.set_yticks([0.5, 2 / 3, 1.0]); axK.set_yticklabels(["1/2", "2/3", "1"])
    axK.set_ylabel("fidelity of Eve's copy")
    axK.set_xlabel(r"correction bits Eve knows, $K$")
    axK.tick_params(axis="x", length=0)
    hK, lK = axK.get_legend_handles_labels()
    order = [lK.index(k) for k in ("no damping", r"damping $\gamma=%.1f$" % GAMMA_D, "classical record", "blind guess")]
    axK.legend([hK[i] for i in order], [lK[i] for i in order], loc="upper left", frameon=False, fontsize=FA,
               handlelength=1.4, borderaxespad=0.2, labelspacing=0.25, handletextpad=0.5)
    X_DIV, M_X0, M_STEP, M_OFF, M_Y = 6.2, 7.66, 2.83, 0.88, DY / 2
    MHW, MHH = 0.38, 0.17
    if LADDER:
        # each model as a ladder on the same fidelity scale; the reference lines continue from the dot plot
        K_H = DH - K_BOT - K_TOP                          # height of the plot area (cm)
        # the message in words, next to the panel letter
        axD.text(0.42, DH + 0.02, "Eve needs both correction bits to beat a classical record", ha="left", va="center",
                 fontsize=FS, color=TXT)
        L_X0 = 1.72 + 4.3                                 # the ladder axes start where the dot plot ends
        L_W = 17.75 - L_X0
        axL = fig.add_axes([L_X0 / 17.9, K_BOT / HT, L_W / 17.9, K_H / HT])
        y0_, y1_ = axK.get_ylim()
        axL.set_xlim(0, L_W); axL.set_ylim(y0_, y1_)
        for sp_ in ("left", "bottom"):
            axL.spines[sp_].set_visible(False)
        axL.set_yticks([])
        axL.axhline(0.5, color=GREY, lw=0.8, zorder=1)
        axL.axhline(2 / 3, color=GREEN, lw=LW, zorder=1)
        U = (y1_ - y0_) / K_H                             # fidelity units per cm
        SLOT = (L_W - 0.35) / 4
        LN = {"0": (0.42, 0.5, "none"), "1": (1.07, 2 / 3, "bit 1"), "2": (1.80, 2 / 3, "bit 2"), "12": (2.46, 1.0, "both")}
        BW, BH = 0.31, 0.15                               # half width and half height of a node (cm)

        def lnode(x_, y_, label, active):
            ec = DARK if active else DOT
            axL.add_patch(FancyBboxPatch((x_ - BW, y_ - BH * U), 2 * BW, 2 * BH * U, mutation_aspect=U,
                                         boxstyle="round,pad=0,rounding_size=0.05", ec=ec, fc="white", lw=0.7,
                                         ls="-" if active else (0, (1.5, 1.5)), zorder=3))
            axL.text(x_, y_, label, ha="center", va="center", fontsize=FA, color=TXT if active else DOT, zorder=4)

        def ledge(p, q, rad=0.0):
            axL.annotate("", xy=q, xytext=p, zorder=2,
                         arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=0.8, shrinkA=0.5, shrinkB=0.5, mutation_scale=6,
                                         connectionstyle="arc3,rad=%g" % rad))

        for i, (name, edges_, reach) in enumerate(MODELS):
            x0_ = 0.35 + i * SLOT
            P = {k: (x0_ + v[0], v[1]) for k, v in LN.items()}
            for a_, b_ in edges_:
                (xa, ya), (xb, yb) = P[a_], P[b_]
                if (a_, b_) == ("0", "1"):
                    ledge((xa + 0.18, ya + BH * U), (xb - 0.2, yb - BH * U))
                elif (a_, b_) == ("0", "2"):
                    ledge((xa + BW, ya + 0.01), (xb - 0.12, yb - BH * U))
                elif (a_, b_) == ("1", "12"):
                    ledge((xa + 0.05, ya + BH * U), (xb - BW, yb - 0.02))
                elif (a_, b_) == ("2", "12"):
                    ledge((xa + 0.1, ya + BH * U), (xb - 0.02, yb - BH * U))
                else:                                     # the direct jump of a burst
                    ledge((xa - 0.12, ya + BH * U), (xb - BW, yb + 0.03), rad=-0.42)
            for k, (x_, y_) in P.items():
                lnode(x_, y_, LN[k][2], k in reach)
            if name == "burst":                           # what a complete break of the encryption does
                axL.text(x0_ + 1.52, 0.80, "complete break", ha="center", va="center", fontsize=FA, color=DARK, zorder=4)
                # ("never alone" is an entry of the key above the sketches, which holds for every sketch)
        axL.set_xticks([0.35 + (i + 0.5) * SLOT - 0.06 for i in range(4)])
        axL.set_xticklabels([m[0] for m in MODELS])
        axL.tick_params(axis="x", length=0)
        # a plain cue under each model name, on the line of the plot's axis label
        # "bit 1, then bit 2" (it was "bit 1 first"): the dotted "bit 2" box of this model is the state "bit 2 alone";
        # bit 2 does leak, second (otherwise the sketch could suggest that bit 2 never leaks)
        CUES = {"independent": "either order", "sequential": "bit 1, then bit 2", "burst": "both together",
                "correlated": "either order or together"}
        for i, m in enumerate(MODELS):
            axL.annotate(CUES[m[0]], xy=(0.35 + (i + 0.5) * SLOT - 0.06, 0.0), xycoords=("data", "axes fraction"),
                         xytext=(0, -17.5), textcoords="offset points", ha="center", va="center", fontsize=FA, color=DARK)
        # Key of the sketches, on the line of the panel letter. Three entries in the order in which the eye comes
        # from the plot:
        #   box level = (open circle of the plot's legend) (no damping)  -- the "both" box at 1 could be taken
        #       for the damped case as well (0.896); "level", since "box heights" can mean the size of a box
        #   (blue arrow, slanted like those of the sketches) allowed leakage step
        #   (dotted box with "bit" in it) never alone  -- a box is what Eve knows; a dotted "bit 2" could be taken for a
        #       bit that never leaks
        # It replaces the heading in words ("steps each leakage model allows (box heights: o no damping)").
        fig.canvas.draw()
        rend_ = fig.canvas.get_renderer()
        YK = DH + 0.02

        def ktext(x_, s_, draw=True):
            """key text, left-aligned at x_; returns the x where it ends (cm). draw=False only measures."""
            t_ = axD.text(x_, YK, s_, ha="left", va="center", fontsize=FA, color=TXT)
            x1_ = t_.get_window_extent(rend_).transformed(axD.transData.inverted()).x1
            if not draw:
                t_.remove()
            return x1_

        KGAP = 0.42                                       # between two entries (cm); handle to label: 0.10
        KBW = 0.25                                        # half width of the key's dotted box (cm), for the word "bit"
        K1, K2, K3, K4 = "box level =", "no damping", "allowed leakage step", "never alone"   # K2: the legend's words
        KEY_W = (sum(ktext(0.0, s_, draw=False) for s_ in (K1, K2, K3, K4)) + 0.36 + KGAP + 0.40 + 0.10 + KGAP
                 + 2 * KBW + 0.10)
        KEY_RIGHT = L_X0 - 0.022 * 17.9 + 0.35 + 3 * SLOT + LN["12"][0] + BW   # right edge of the last "both" box
        xk = ktext(KEY_RIGHT - KEY_W, K1)                   # the key ends where the last sketch ends
        assert KEY_RIGHT - KEY_W > 8.2, ("the key of the sketches starts too close to the header, which ends at 7.3",
                                         KEY_RIGHT - KEY_W)
        axD.add_patch(Circle((xk + 0.18, YK), 2.2 / 72 * 2.54, fc="white", ec=TXT, lw=0.9, zorder=5,
                             clip_on=False))                # the marker of the legend: diameter 4.4 pt, edge 0.9 pt
        xk = ktext(xk + 0.36, K2) + KGAP
        axD.annotate("", xy=(xk + 0.40, YK + 0.11), xytext=(xk, YK - 0.11), zorder=2, annotation_clip=False,
                     arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=0.8, shrinkA=0, shrinkB=0, mutation_scale=6))
        xk = ktext(xk + 0.40 + 0.10, K3) + KGAP
        axD.add_patch(FancyBboxPatch((xk, YK - BH), 2 * KBW, 2 * BH, boxstyle="round,pad=0,rounding_size=0.05", ec=DOT,
                                     fc="white", lw=0.7, ls=(0, (1.5, 1.5)), zorder=3, clip_on=False))
        axD.text(xk + KBW, YK, "bit", ha="center", va="center", fontsize=FA, color=DOT, zorder=4)
        KEY_END = ktext(xk + 2 * KBW + 0.10, K4)
        print("key of the sketches: from %.2f to %.2f cm (last sketch ends at %.2f)" % (KEY_RIGHT - KEY_W, KEY_END, KEY_RIGHT))
if not LADDER:
    axD.add_collection(LineCollection([[(X_DIV, 0.25), (X_DIV, DH - 0.1)]], colors=LIGHT, linewidths=0.7, zorder=1))
# one small diagram per leakage model: the transitions it allows (blue), classes it never reaches (grey, dotted)
for i, (name, edges_, reach) in enumerate([] if LADDER else MODELS):
    cx = M_X0 + M_STEP * i
    MP = {"0": (cx - M_OFF, 1.35 + M_Y), "1": (cx, 2.05 + M_Y), "2": (cx, 0.65 + M_Y), "12": (cx + M_OFF, 1.35 + M_Y)}
    for a_, b_ in edges_:
        dedge(MP[a_], MP[b_], MHW, MHH, BLUE)
    for k, (x_, y_) in MP.items():
        dnode(x_, y_, MHW, MHH, k, active=(k in reach))
    axD.text(cx, 2.62 + M_Y, name, ha="center", va="center", fontsize=FA, color=TXT)
if not LADDER:
    axD.text(M_X0 + 1.5 * M_STEP, 3.25 + DY, MODELS_TITLE, ha="center", va="center", fontsize=FA, color=TXT)

# ---------- labels, audit, save ----------
for (xf, yf, s) in ((0.006, (13.65 + DY) / HT, "A"), (0.006, (8.45 + DY) / HT, "B"), (0.515, (8.45 + DY) / HT, "C"),
                    (0.006, (3.62 + DY) / HT, "D")):
    fig.text(xf, yf, s, fontsize=8.5, fontweight="bold", ha="left", va="top")
report = scifig.audit(fig, target_width=17.9)
scifig.save(fig, os.path.join(HERE, OUT_NAME))
print("saved", os.path.join(HERE, OUT_NAME + ".pdf"))
