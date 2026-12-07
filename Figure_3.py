"""Illustrative paired flux responses and their integrals for Global Change Biology Perspective.
Run with numpy and matplotlib."""
from pathlib import Path
import argparse
import numpy as np
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--preview", type=Path, help="Optional PNG preview path")
args = parser.parse_args()
out = Path(__file__).resolve().parent

mpl.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.4,
    "svg.fonttype": "none",
    "pdf.fonttype": 42,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.linewidth": 0.65,
})

ink = "#203642"
soft = "#52646e"
low = "#a4532c"
high = "#156d83"
high_ox = "#5d9aa8"
rule = "#c0ced1"
event = "#f5e8d5"
fall = "#e2eff1"

fig = plt.figure(figsize=(8.0, 7.35), facecolor="white")


def label(x, y, s, sz=8.4, **kw):
    fig.text(x, y, s, fontsize=sz, color=kw.pop("color", ink), va=kw.pop("va", "top"), **kw)


def heading(x, y, letter, s):
    label(x, y, letter, 13, weight="bold")
    label(x + 0.030, y - 0.004, s, 10.5, weight="bold")


def hline(x1, x2, y):
    fig.add_artist(Line2D([x1, x2], [y, y], lw=0.7, color=rule, transform=fig.transFigure))


def sample(x, y, s, color, style):
    fig.add_artist(Line2D([x, x + 0.027], [y, y], lw=2, color=color, ls=style, transform=fig.transFigure))
    label(x + 0.034, y + 0.001, s, 8.1, va="center")


t = np.linspace(0, 1, 1001)
pulse_start, pulse_end = 0.12, 0.47
drop_start, drop_end = 0.60, 0.78


def pulse(left, right):
    """Smooth finite-duration pulse with unit time integral."""
    u = np.clip((t - left) / (right - left), 0, 1)
    return 2 * np.sin(np.pi * u) ** 2 / (right - left) * ((t > left) & (t < right))


def integral(rate):
    return np.r_[0, np.cumsum((rate[1:] + rate[:-1]) * np.diff(t) * 0.5)]


early = pulse(0.12, 0.56)
early_lag = pulse(0.18, 0.64)  # lagged thermal/transport response under deeper water
late_min = pulse(0.52, 0.90)   # delayed deep-column mineralization & mixing/drawdown release
bubbles = pulse(0.60, 0.83)    # pressure-relief release during drawdown

# Amounts in arbitrary within-gas units. All arrays represent perturbed minus control.
# Panel b (CO2): Lower water (constant depth) shows net uptake returning smoothly to zero (no drawdown bump).
# High water then drawdown shows weaker illuminated fixation followed by lagged mineralization/ventilation release.
co2_low = -0.76 * early
co2_high = -0.15 * early + 0.52 * late_min

# Panel c (CH4): High water shows attenuated, thermally lagged warming response + drawdown pulse.
# Benchmark (dashed): no extra oxidation during storage/ascent -> same cumulative total.
# Oxidized branch (dotted): extra oxidation during storage/ascent -> lower cumulative total.
ch4_low = 0.58 * early
ch4_high = 0.12 * early_lag + 0.46 * bubbles
ch4_high_ox = 0.12 * early_lag + 0.28 * bubbles

# Panel d (N2O): Deeper water shows lagged and smaller emission response due to enhanced reduction to N2.
n2o_low = 0.64 * early
n2o_high = 0.25 * early_lag

assert integral(co2_low)[-1] < 0 < integral(co2_high)[-1]
assert np.max(np.abs(co2_low[t >= drop_start])) < 1e-12  # no phantom drawdown bump in constant lower water
assert abs(integral(ch4_high - ch4_low)[-1]) < 1e-8
assert integral(ch4_high_ox)[-1] < integral(ch4_low)[-1]
assert integral(ch4_low - ch4_high)[t < drop_start].min() > -1e-8
assert 0 < integral(n2o_high)[-1] < integral(n2o_low)[-1]

# Top panel a
heading(0.025, 0.980, "a", "One disturbance, two water-depth histories")
sample(0.565, 0.961, "Lower water", low, "-")
sample(0.737, 0.961, "High water then drawdown", high, "--")


def background(ax):
    ax.axvspan(pulse_start, pulse_end, color=event, lw=0, zorder=-3)
    ax.axvspan(drop_start, drop_end, color=fall, lw=0, zorder=-3)
    ax.set_xlim(0, 1)


def trace(ax, ys, extra=None):
    for y, c, ls in zip(ys, (low, high), ("-", "--")):
        ax.plot(t, y, c=c, ls=ls, lw=1.8, solid_capstyle="round", dash_capstyle="round")
    if extra is not None:
        y_ex, c_ex, ls_ex = extra
        ax.plot(t, y_ex, c=c_ex, ls=ls_ex, lw=1.45, dash_capstyle="round")


def blank(ax):
    ax.spines[:].set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([])


ax = fig.add_axes([0.085, 0.782, 0.370, 0.118])
background(ax)
blank(ax)
u = np.clip((t - drop_start) / (drop_end - drop_start), 0, 1)
h = 1 - (3 * u * u - 2 * u * u * u)
trace(ax, (np.full_like(t, 0.28), 0.28 + 0.59 * h))
ax.set_ylim(0, 1)
ax.axhline(0, c=rule, lw=1)
ax.text(-0.085, 0.5, "Water depth", rotation=90, transform=ax.transAxes, va="center", fontsize=8.2, color=soft)
for x, s in [((pulse_start + pulse_end) / 2, "Disturbance"), ((drop_start + drop_end) / 2, "Drawdown")]:
    ax.text(x, 1.065, s, ha="center", fontsize=8.2, color=soft, transform=ax.transAxes)
ax.text(0.995, -0.05, "Time →", ha="right", transform=ax.transAxes, color=soft, va="top")

label(0.509, 0.905, "From local column pathways to water–air exchange", 8.8, weight="bold")
label(0.509, 0.867, r"$\Delta j_g=\Delta[k_g(C_{g,\mathrm{e}}-C_{g,\mathrm{eq}})]+\Delta e_g$", 12.1)
label(
    0.509,
    0.819,
    "Δ compares perturbed and control fluxes at the same\ndepth history (Eq. 3). The two responses are then compared.",
    8.1,
    linespacing=1.35,
)
hline(0.028, 0.97, 0.738)

xs = [0.097, 0.404, 0.710]
width = 0.258
headers = [
    ("b", r"$\mathrm{CO_2}$ balance", "Nutrient pulse\nC fixation versus mineralization"),
    ("c", r"$\mathrm{CH_4}$ release", "Heat pulse\nThermal lag, storage & release"),
    ("d", r"$\mathrm{N_2O}$ exchange", "Nitrate pulse\nN₂O formation and reduction"),
]
for x, (letter, title, forcing) in zip(xs, headers):
    heading(x - 0.026, 0.718, letter, title)
    label(x + 0.005, 0.677, forcing, 8.0, color=soft, linespacing=1.25)


def plotrow(ax, ys, extra=None):
    background(ax)
    all_ys = list(ys) + ([extra[0]] if extra is not None else [])
    lower = min(np.min(y) for y in all_ys)
    upper = max(np.max(y) for y in all_ys)
    spread = max(upper - lower, 1e-8)
    ax.set_ylim(lower - 0.14 * spread, upper + 0.16 * spread)
    ax.axhline(0, c="#76878b", lw=0.7)
    ax.text(-0.018, 0, "0", ha="right", va="center", transform=ax.get_yaxis_transform(), fontsize=7.2, color=soft)
    trace(ax, ys, extra=extra)
    blank(ax)


pairs = [(co2_low, co2_high), (ch4_low, ch4_high), (n2o_low, n2o_high)]
extras_flux = [None, (ch4_high_ox, high_ox, ":"), None]
extras_cum = [None, (integral(ch4_high_ox), high_ox, ":"), None]

for idx, (x, pair, ex_f, ex_c) in enumerate(zip(xs, pairs, extras_flux, extras_cum)):
    fax = fig.add_axes([x, 0.482, width, 0.145])
    plotrow(fax, pair, extra=ex_f)
    cax = fig.add_axes([x, 0.289, width, 0.135])
    accum = tuple(integral(rate) for rate in pair)
    plotrow(cax, accum, extra=ex_c)
    if idx == 1:
        cax.text(
            0.98,
            0.54,
            "with extra\noxidation",
            ha="right",
            va="top",
            transform=cax.transAxes,
            fontsize=6.9,
            color=high_ox,
            style="italic",
            linespacing=1.1,
        )
    cax.text(0.99, -0.065, "Time →", transform=cax.transAxes, ha="right", va="top", color=soft, fontsize=7.8)

label(0.037, 0.553, "Flux response", 8.3, rotation=90, ha="center", va="center", weight="bold")
label(0.032, 0.358, "Cumulative\nresponse", 8.3, rotation=90, ha="center", va="center", weight="bold", linespacing=1.1)

summaries = [
    "Opposite cumulative responses",
    "Delayed pulse (lower if oxidized)",
    "A smaller emission response",
]
for x, txt in zip(xs, summaries):
    label(x, 0.240, txt, 8.3, weight="bold")

for fmt in ("pdf", "svg"):
    fig.savefig(out / f"Figure_3.{fmt}", bbox_inches="tight", pad_inches=0.08)
fig.savefig(out / "Figure_3.png", dpi=320, bbox_inches="tight", pad_inches=0.08)
if args.preview:
    args.preview.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.preview, dpi=320, bbox_inches="tight", pad_inches=0.08)
plt.close(fig)
print("Generated Figure_3 PDF/SVG/PNG")
