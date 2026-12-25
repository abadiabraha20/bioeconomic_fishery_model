# =============================================================================
# Fig1.png  (fig:isoelastic_mpe)  -- FINAL, VERIFIED
# Panel (A): Phi(x) for eps = 0.87, 1.00, 1.40 -> unique root (Theorem 3.4)
# Panel (B): Revenue p*D_iso(p) on log-log axes -> p^(1-eps) grows/decays
# Panel (C): Supply S(p) vs pure isoelastic vs LINEAR (budget-saturated)
#            Auto-searches (A_lin, a_lin) so S and D_lin cross 3 times.
# =============================================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import brentq

# -----------------------------------------------------------------------------
# Global styling
# -----------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "axes.grid": False,
    "lines.linewidth": 2.5,
    "font.size": 11,
    "axes.labelsize": 11.5,
    "xtick.labelsize": 10,
    "ytick.labelsize": 10,
    "legend.fontsize": 9.5,
    "legend.frameon": True,
    "legend.edgecolor": "black",
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
})

def style_ax(ax, xlim=None, ylim=None):
    ax.grid(False)
    for s in ["top", "right", "bottom", "left"]:
        ax.spines[s].set_visible(True)
    if xlim is not None:
        ax.set_xlim(xlim)
    if ylim is not None:
        ax.set_ylim(ylim)

# -----------------------------------------------------------------------------
# Normalized parameters: p_min = c/(q*k) = 1.0
# Supply S(p) = (r*c/(p*q))*(1 - c/(p*q*k))  peaks at p = 2*p_min
# -----------------------------------------------------------------------------
r_s, c_s, q_s, k_s = 0.32, 1.0, 0.25, 4.0
p_min_s = c_s / (q_s * k_s)          # = 1.0
eps_s   = 0.87
A_tilde = 0.65                        # for panels (A) and (B)

def S_supply(p):
    return (r_s * c_s / (p * q_s)) * (1.0 - c_s / (p * q_s * k_s))

# -----------------------------------------------------------------------------
# Auto-search for linear-demand parameters (A_lin, a_lin) with EXACTLY 3 roots
# of S(p) = A_lin - a_lin * p on (p_min, inf).  We prefer the midpoint of the
# widest 3-root window in `a` (best visual separation of the 3 roots).
# -----------------------------------------------------------------------------
p_grid = np.linspace(p_min_s + 1e-4, 20.0, 40000)
S_grid = S_supply(p_grid)

def count_roots(A_lin, a_lin):
    D = np.maximum(0.0, A_lin - a_lin * p_grid)
    g = S_grid - D
    return int(np.sum(np.diff(np.sign(g)) != 0))

best = None
for A_try in np.linspace(0.05, r_s * k_s / 3.0 - 1e-4, 200):
    a_candidates = [a_try for a_try in np.linspace(0.001, 0.40, 600)
                    if count_roots(A_try, a_try) == 3]
    if len(a_candidates) >= 2:
        a_lo, a_hi = min(a_candidates), max(a_candidates)
        width = a_hi - a_lo
        if best is None or width > best[2]:
            best = (A_try, 0.5 * (a_lo + a_hi), width, a_lo, a_hi)

if best is None:
    raise RuntimeError("No (A_lin, a_lin) with 3 roots found — widen search.")

A_lin, a_lin, width, a_lo, a_hi = best
print(f"Auto-selected: A_lin={A_lin:.4f}, a_lin={a_lin:.4f} "
      f"(3-root window a in [{a_lo:.4f}, {a_hi:.4f}], width={width:.4f})")

def D_lin(p):
    return np.maximum(0.0, A_lin - a_lin * p)

# -----------------------------------------------------------------------------
# FIGURE
# -----------------------------------------------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(15, 4.6))

# -----------------------------------------------------------------------------
# Panel (A): Phi(x) for three elasticities -> unique root each
# -----------------------------------------------------------------------------
x = np.linspace(c_s, 4.0, 500)
for eps, col, lbl in [
    (0.87, "blue",  r"$\epsilon = 0.87$ (inelastic)"),
    (1.00, "black", r"$\epsilon = 1.00$ (unit-elastic)"),
    (1.40, "red",   r"$\epsilon = 1.40$ (elastic)"),
]:
    Phi_x = r_s * c_s * (x - c_s) - A_tilde * q_s * k_s * (x ** (1.0 - eps))
    axes[0].plot(x - c_s, Phi_x, color=col, lw=2.5, label=lbl)

axes[0].axhline(0, color="green", ls="--", lw=1.8)
axes[0].set_xlabel(r"$x - c$ (excess price index)")
axes[0].set_ylabel(r"$\Phi(x)$")
axes[0].text(0.03, 0.92, "(A)", transform=axes[0].transAxes, fontweight="bold")
axes[0].legend(loc="lower right")
style_ax(axes[0], xlim=(0, 3.0))

# -----------------------------------------------------------------------------
# Panel (B): Revenue p*D_iso(p) = A_tilde * p^(1-eps) on log-log axes
# -----------------------------------------------------------------------------
p_arr = np.logspace(np.log10(p_min_s), np.log10(1000.0 * p_min_s), 600)
for eps, col, lbl in [
    (0.87, "blue",  r"$\epsilon = 0.87$ (grows)"),
    (1.00, "black", r"$\epsilon = 1.00$ (constant)"),
    (1.40, "red",   r"$\epsilon = 1.40$ (decays)"),
]:
    axes[1].loglog(p_arr / p_min_s, A_tilde * p_arr ** (1.0 - eps),
                   color=col, lw=2.5, label=lbl)

axes[1].set_xlabel(r"$p / p_{\min}$ (log scale)")
axes[1].set_ylabel(r"Revenue $p D_{\mathrm{iso}}(p)$ (log scale)")
axes[1].text(0.03, 0.92, "(B)", transform=axes[1].transAxes, fontweight="bold")
axes[1].legend(loc="lower left")
style_ax(axes[1])

# -----------------------------------------------------------------------------
# Panel (C): Supply vs pure isoelastic vs linear (budget-saturated) -> 3 roots
# -----------------------------------------------------------------------------
p_c = np.linspace(p_min_s + 1e-4, 25.0, 8000)
S_p   = S_supply(p_c)
D_iso = A_tilde * (p_c ** (-eps_s))
D_sat = D_lin(p_c)

diff = S_p - D_sat
idx  = np.where(np.diff(np.sign(diff)) != 0)[0]
roots_p = []
for i in idx:
    try:
        pr = brentq(lambda p: S_supply(p) - D_lin(p), p_c[i], p_c[i + 1])
        roots_p.append(pr)
    except ValueError:
        pass

axes[2].plot(p_c - p_min_s, S_p,   color="black", lw=2.5, label=r"Supply $S(p)$")
axes[2].plot(p_c - p_min_s, D_iso, color="blue",  lw=2.0, ls="--",
             label=r"Pure isoelastic $D_{\mathrm{iso}}$")
axes[2].plot(p_c - p_min_s, D_sat, color="red",   lw=2.5,
             label=r"Linear (budget-saturated) $D_{\mathrm{lin}}$")

colors_roots = ["blue", "red", "green"]
labels_roots = [r"$\mathbf{e}_1^*$", r"$\mathbf{e}_2^*$", r"$\mathbf{e}_3^*$"]

for k_idx, pr in enumerate(roots_p[:3]):
    qr = S_supply(pr)
    axes[2].scatter([pr - p_min_s], [qr], color=colors_roots[k_idx],
                    s=75, zorder=6, edgecolor="black", linewidth=0.9)
    # Repositioned labels: all above-right, clear of the dashed blue curve
    offsets = [(0.40, 0.040), (0.85, 0.045), (-0.85, 0.040)]
    dx, dy = offsets[k_idx]
    axes[2].annotate(labels_roots[k_idx],
                     xy=(pr - p_min_s, qr),
                     xytext=(pr - p_min_s + dx, qr + dy),
                     fontsize=10, fontweight="bold",
                     arrowprops=dict(arrowstyle="-", color="gray", lw=0.8))

x_max_C = (roots_p[-1] - p_min_s) + 1.5 if len(roots_p) == 3 else 8.0
axes[2].set_xlabel(r"$p - p_{\min}$ (normalized price)")
axes[2].set_ylabel(r"Quantity (normalized)")
axes[2].text(0.03, 0.92, "(C)", transform=axes[2].transAxes, fontweight="bold")
axes[2].legend(loc="upper right")
style_ax(axes[2], xlim=(0, x_max_C), ylim=(0, 0.55))

plt.tight_layout()
plt.savefig("Fig1.png")
plt.show()

# -----------------------------------------------------------------------------
# Diagnostic
# -----------------------------------------------------------------------------
print(f"\nPanel (C): found {len(roots_p)} intersections of S(p) and D_lin(p):")
for i, pr in enumerate(roots_p[:3], start=1):
    print(f"  e_{i}*: p* - p_min = {pr - p_min_s:.3f},  q* = {S_supply(pr):.4f}")

assert len(roots_p) == 3, (
    f"Expected 3 roots, got {len(roots_p)}. "
    f"Widen the (A_lin, a_lin) search grid."
)