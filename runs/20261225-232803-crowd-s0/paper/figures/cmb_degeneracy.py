import matplotlib.pyplot as plt
import numpy as np

# Figure with two panels: H0 vs N_eff (fixed acoustic angle) and theta_D/theta_* vs N_eff
fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(6.5, 4), sharex=False)

# --- Left panel: H0 required to hold 100 theta_* = 1.0411 ---
N_eff_H0 = np.array([
    3.044,  # f-s0-00004
    3.33,   # f-s0-00096
    4.0,    # f-s0-00006
    4.044,  # f-s0-00080
])
H0_vals = np.array([
    67.3339,  # f-s0-00012
    70.7279,  # f-s0-00096
    78.7515,  # f-s0-00006
    79.2821,  # f-s0-00080
])

# Linear fit from findings: H0 = 67.3918 + 11.8361*(N_eff - 3.044)
H0_fit_intercept = 67.3918  # f-s0-00059
H0_fit_slope = 11.8361  # f-s0-00059
N_eff_pivot = 3.044  # f-s0-00004
N_eff_grid = np.linspace(3.0, 4.2, 100)
H0_grid = H0_fit_intercept + H0_fit_slope * (N_eff_grid - N_eff_pivot)

ax0.plot(N_eff_grid, H0_grid, color='tab:blue', lw=1.5, label=r'fixed $100\theta_*=1.0411$ fit')
ax0.plot(N_eff_H0, H0_vals, color='tab:blue', marker='o', ms=4, ls='none', label=r'CAMB points')

ax0.set_xlabel(r'$N_{\rm eff}$')
ax0.set_ylabel(r'$H_0$ [km s$^{-1}$ Mpc$^{-1}$]')
ax0.set_xlim(2.9, 4.3)
ax0.set_ylim(65, 82)
ax0.tick_params(direction='in', top=True, right=True)
ax0.grid(alpha=0.2)
ax0.legend(frameon=True, fontsize=7, loc='upper left')

# --- Right panel: theta_D / theta_* vs N_eff ---
# Fixed H0 = 67.36 series
N_eff_fixedH0 = np.array([
    3.044,  # f-s0-00004
    4.0,    # f-s0-00022
    5.0,    # f-s0-00022
])
ratio_fixedH0 = np.array([
    0.154429,  # f-s0-00004
    0.1579,    # f-s0-00022
    0.1612,    # f-s0-00022
])

# Fixed theta_* (H0 adjusted) series
theta_D_4044 = 0.164515  # f-s0-00080
theta_star_fid = 1.0411  # f-s0-00006
ratio_4044_fixedTheta = theta_D_4044 / theta_star_fid

N_eff_fixedTheta = np.array([
    3.044,  # f-s0-00004
    4.0,    # f-s0-00017
    4.044,  # f-s0-00080
])
ratio_fixedTheta = np.array([
    0.154429,  # f-s0-00004
    0.157869,  # f-s0-00017
    ratio_4044_fixedTheta,  # f-s0-00080
])

ax1.plot(N_eff_fixedH0, ratio_fixedH0, color='tab:orange', marker='s', ms=4, ls='-', label=r'fixed $H_0$')
ax1.plot(N_eff_fixedTheta, ratio_fixedTheta, color='tab:blue', marker='o', ms=4, ls='--', label=r'fixed $100\theta_*=1.0411$')

ax1.set_xlabel(r'$N_{\rm eff}$')
ax1.set_ylabel(r'$\theta_{\rm D}/\theta_*$')
ax1.set_xlim(2.9, 5.2)
ax1.set_ylim(0.152, 0.163)
ax1.tick_params(direction='in', top=True, right=True)
ax1.grid(alpha=0.2)
ax1.legend(frameon=True, fontsize=7, loc='upper left')

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
