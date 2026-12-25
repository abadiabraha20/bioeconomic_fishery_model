# =============================================================================
# Fig2.png  (fig:spatial_threshold)  -- FINAL CORRECT TOPOLOGY
# Mechanism: q_eff(theta) = q*(1-theta)   (reduced access)
#            r_eff(theta) = r*(1 + 0.5*m) (dispersal boost, m-independent of theta)
# Topology:  saddle e2* + overexploited e3* annihilate at theta_c -> sustainable
#            e1* is the sole survivor for theta > theta_c.
# =============================================================================

import numpy as np
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "serif", "mathtext.fontset": "cm",
    "lines.linewidth": 2.5, "font.size": 11,
    "axes.labelsize": 11.5, "xtick.labelsize": 10, "ytick.labelsize": 10,
    "legend.fontsize": 9.5, "legend.frameon": True, "legend.edgecolor": "black",
    "savefig.dpi": 300, "savefig.bbox": "tight",
})

def style_ax(ax, xlim=None, ylim=None):
    ax.grid(False)
    for s in ["top", "right", "bottom", "left"]:
        ax.spines[s].set_visible(True)
    if xlim is not None: ax.set_xlim(xlim)
    if ylim is not None: ax.set_ylim(ylim)

# -----------------------------------------------------------------------------
# Normalized parameters
# -----------------------------------------------------------------------------
r, k, q, c = 1.0, 6.0, 1.0, 1.5
A = 1.0
M_DISP = 0.5

def r_eff_of(theta, m=0.0):
    # Dispersal helps; theta does NOT reduce r_eff (reserve protects stock)
    return r * (1.0 + M_DISP * m)

def q_eff_of(theta, m=0.0):
    # Reduced access: available catchability shrinks with theta
    return q * max(1.0 - theta, 0.02)

def cubic_coeffs(a_val, r_eff, q_eff):
    return [a_val * q_eff**2 * k, -A * q_eff**2 * k,
            r_eff * c * q_eff * k, -r_eff * c**2]

def cubic_roots(a_val, r_eff, q_eff):
    coeffs = cubic_coeffs(a_val, r_eff, q_eff)
    roots = np.roots(coeffs)
    real_r = np.sort(roots[np.isclose(roots.imag, 0.0, atol=1e-9)].real)
    pm = c / (q_eff * k)
    return real_r[real_r > pm]

def cubic_discriminant(a_val, r_eff, q_eff):
    c3, c2, c1, c0 = cubic_coeffs(a_val, r_eff, q_eff)
    return (18*c3*c2*c1*c0 - 4*c2**3*c0 + c2**2*c1**2
            - 4*c3*c1**3 - 27*c3**2*c0**2)

# -----------------------------------------------------------------------------
# Locate the 3-root a-window at (theta=0, m=0)
# -----------------------------------------------------------------------------
r0 = r_eff_of(0.0, 0.0)
q0 = q_eff_of(0.0, 0.0)

a_scan = np.linspace(0.001, 5.0, 20000)
disc_vals = np.array([cubic_discriminant(a, r0, q0) for a in a_scan])
three_mask = disc_vals > 0
if not three_mask.any():
    raise RuntimeError("No 3-root region in a — adjust A.")

a_lo = a_scan[three_mask].min()
a_hi = a_scan[three_mask].max()
a_norm = 0.5 * (a_lo + a_hi)
print(f"3-root window at (theta=0, m=0): a in ({a_lo:.4f}, {a_hi:.4f})")
print(f"Chosen a_norm = {a_norm:.4f}")

rts0 = cubic_roots(a_norm, r0, q0)
print(f"Roots at (theta=0, m=0): {rts0}")
assert len(rts0) == 3, f"Expected 3 roots at theta=0, got {len(rts0)}"

# -----------------------------------------------------------------------------
# Find theta_c at m = 0.10
# -----------------------------------------------------------------------------
m_star = 0.10

def has_three(theta, m_val, a_val):
    return len(cubic_roots(a_val, r_eff_of(theta, m_val),
                           q_eff_of(theta, m_val))) == 3

thetas = np.linspace(0.0, 0.95, 1000)
flags = np.array([has_three(th, m_star, a_norm) for th in thetas])
if not flags.any():
    raise RuntimeError("No 3-root region found in theta.")
theta_c = thetas[flags].max()

lo, hi = theta_c - 0.005, min(theta_c + 0.005, 0.99)
for _ in range(50):
    mid = 0.5 * (lo + hi)
    if has_three(mid, m_star, a_norm):
        lo = mid
    else:
        hi = mid
theta_c = lo
print(f"theta_c at m=0.10 = {theta_c:.4f}")

# -----------------------------------------------------------------------------
# Panel (A): theta_c(m)
# -----------------------------------------------------------------------------
def theta_c_of_m(m_val, a_val):
    th_grid = np.linspace(0.0, 0.95, 400)
    flags = np.array([has_three(th, m_val, a_val) for th in th_grid])
    if not flags.any(): return np.nan
    return th_grid[flags].max()

m_vals = np.linspace(0.02, 0.60, 40)
theta_c_m = np.array([theta_c_of_m(mv, a_norm) for mv in m_vals])
valid = ~np.isnan(theta_c_m)
if valid.any():
    theta_c_m = np.interp(m_vals, m_vals[valid], theta_c_m[valid])
theta_c_at_mstar = float(np.interp(m_star, m_vals, theta_c_m))

# -----------------------------------------------------------------------------
# Panel (B): 3 branches at m = 0.10, sorted by price ascending
# -----------------------------------------------------------------------------
theta_arr = np.linspace(0.005, theta_c - 0.003, 250)
branches = [[], [], []]

for th in theta_arr:
    qe = q_eff_of(th, m_star)
    rts = cubic_roots(a_norm, r_eff_of(th, m_star), qe)
    if len(rts) == 3:
        # rts sorted ascending by p
        #   rts[0] = lowest price  -> sustainable e1* (highest stock n = c/(p*q))
        #   rts[1] = middle price  -> saddle e2*
        #   rts[2] = highest price -> overexploited e3* (lowest stock)
        for k_idx in range(3):
            n_val = c / (rts[k_idx] * qe)
            branches[k_idx].append((th, n_val))

def to_xy(lst):
    if not lst: return np.array([]), np.array([])
    arr = np.array(lst)
    return arr[:, 0], arr[:, 1]

print(f"Branch sizes: {[len(b) for b in branches]}")

# =============================================================================
# FIGURE
# =============================================================================
fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.7))

axA = axes[0]
axA.plot(m_vals, theta_c_m, color="blue", lw=2.5, label=r"$\theta_c(m)$")
axA.fill_between(m_vals, 0, theta_c_m, color="cyan", alpha=0.25,
                 label="Bistable (3 equilibria)")
axA.scatter([m_star], [theta_c_at_mstar], color="red", s=70, zorder=6,
            edgecolor="black", linewidth=0.9,
            label=fr"$m=0.10$: $\theta_c={theta_c_at_mstar:.2f}$")
axA.set_xlabel(r"Dispersal rate $m$ (year$^{-1}$)")
axA.set_ylabel(r"Reserve fraction $\theta$")
axA.text(0.03, 0.91, "(A)", transform=axA.transAxes, fontweight="bold")
axA.legend(loc="upper right")
style_ax(axA, xlim=(0, 0.60), ylim=(0, min(1.0, max(0.8, theta_c_m.max()*1.1))))

axB = axes[1]
for k_idx, col, lbl, ls in [
    (0, "blue",  r"Sustainable $\mathbf{e}_1^*$",    "-"),
    (1, "red",   r"Saddle $\mathbf{e}_2^*$",         "--"),
    (2, "green", r"Overexploited $\mathbf{e}_3^*$",  "-"),
]:
    th_a, n_a = to_xy(branches[k_idx])
    if len(th_a):
        axB.plot(th_a, n_a, color=col, lw=2.5, ls=ls, label=lbl)

axB.axvline(theta_c, color="black", ls=":", lw=1.3,
            label=fr"$\theta_c = {theta_c:.2f}$")

axB.set_xlabel(r"Reserve fraction $\theta$")
axB.set_ylabel(r"Equilibrium biomass $n^*$")
axB.text(0.03, 0.91, "(B)", transform=axB.transAxes, fontweight="bold")
axB.legend(loc="best")
style_ax(axB, xlim=(0, theta_c + 0.05),
         ylim=(0, max(6.0, max([b[-1][1] for b in branches if b])*1.2)))

plt.tight_layout()
plt.savefig("Fig2.png")
plt.show()

print(f"\n=== Summary ===")
print(f"  a_norm = {a_norm:.4f}   (window [{a_lo:.4f}, {a_hi:.4f}])")
print(f"  theta_c (m=0.10) = {theta_c_at_mstar:.4f}")
for k_idx, name in enumerate(["sustainable", "saddle", "overexploited"]):
    if branches[k_idx]:
        th_lo, th_hi = branches[k_idx][0][0], branches[k_idx][-1][0]
        n_lo, n_hi = branches[k_idx][0][1], branches[k_idx][-1][1]
        print(f"  {name:15s}: theta [{th_lo:.3f}, {th_hi:.3f}], n* [{n_lo:.3f}, {n_hi:.3f}]")