"""MATH 341 plotting helpers (F06, Q31). Figures must read in grayscale: never rely on color alone.

    from styles.diffeq_plot import use_style, label_line, slope_field, EQ_STYLE
    use_style()

Conventions (UNITS_CONVENTIONS.md): axes name quantity, symbol and unit ("Time $t$ (h)").
Prefer direct labels on curves (label_line) to color-keyed legends.
"""
import os
import numpy as np
import matplotlib.pyplot as plt

_HERE = os.path.dirname(os.path.abspath(__file__))
STYLE = os.path.join(_HERE, "diffeq_gray.mplstyle")

# Styles for special elements, so the same thing looks the same everywhere.
EXACT = dict(color="black", linestyle="-", linewidth=2.0)          # exact solution
APPROX = dict(color="0.35", linestyle="--", marker="o", markersize=4)  # numerical approximation
EQ_STYLE = dict(color="black", linestyle=":", linewidth=1.2)        # equilibrium lines
FIELD = dict(color="0.6", linewidth=0.8, linestyle="-")             # slope-field segments


def use_style():
    """Apply the shared style (idempotent)."""
    plt.style.use(STYLE)


def label_line(ax, line, text, x=None, dx=0.0, dy=0.0, **kw):
    """Write `text` next to `line` (a Line2D) at data coordinate x (default: 85% along)."""
    xs, ys = line.get_xdata(), line.get_ydata()
    if x is None:
        x = xs[0] + 0.85 * (xs[-1] - xs[0])
    y = np.interp(x, xs, ys)
    kw.setdefault("fontsize", 10)
    kw.setdefault("va", "bottom")
    ax.text(x + dx, y + dy, text, color=line.get_color(), **kw)


def slope_field(ax, f, t_range, x_range, n=21, length=0.7):
    """Draw short gray segments of slope f(t, x) on a grid (grayscale-safe)."""
    t = np.linspace(*t_range, n)
    x = np.linspace(*x_range, n)
    T, X = np.meshgrid(t, x)
    S = f(T, X)
    dt = (t_range[1] - t_range[0]) / (n - 1) * length
    dx_scale = (x_range[1] - x_range[0]) / (t_range[1] - t_range[0])
    norm = np.sqrt(1 + (S / dx_scale) ** 2)
    u = dt / norm / 2
    v = S * u
    from matplotlib.collections import LineCollection
    segs = np.stack([np.stack([T - u, X - v], -1), np.stack([T + u, X + v], -1)], -2).reshape(-1, 2, 2)
    ax.add_collection(LineCollection(segs, colors=FIELD["color"], linewidths=FIELD["linewidth"], linestyles="solid", zorder=1))
    ax.set_xlim(*t_range)
    ax.set_ylim(*x_range)
