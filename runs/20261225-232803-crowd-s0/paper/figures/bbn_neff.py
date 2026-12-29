import matplotlib.pyplot as plt
import numpy as np

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 4), sharex=True)

# x axis: Delta N_eff
x = np.linspace(0, 1.1, 200)

# --- BBN anchors and slopes ---
yp_sm = 0.247187  # f-s0-00005
yp_sm_alt = 0.2469  # f-s0-00040
yp_sm_err = 0.0003  # f-s0-00040
yp_th = 0.259828  # f-s0-00061
yp_th_alt = 0.2596  # f-s0-00089
yp_slope_shift = 0.012641  # f-s0-00061
yp_slope_local = 0.01351  # f-s0-00089

dh_sm = 2.4483  # f-s0-00005
dh_sm_raw = 2.4483e-05  # f-s0-00005
dh_th = 2.78143  # f-s0-00061
dh_th_raw = 2.78143e-05  # f-s0-00061
dh_th_alt = 2.777  # f-s0-00089
dh_shift = 3.3313e-06  # f-s0-00061
dh_slope_local = 0.3308  # f-s0-00089

yp_obs = 0.2453  # f-s0-00040
yp_obs_err = 0.0034  # f-s0-00040

delta_neff_0 = 0  # f-s0-00005
delta_neff_1 = 1  # f-s0-00061
delta_neff_1_alt = 1  # f-s0-00089

thresh_joint = 0.49  # f-s0-00076
thresh_95 = 0.548  # f-s0-00089

# predicted lines (linear interpolation between SM anchor and thermalized point)
yp_line = yp_sm + yp_slope_shift * x  # f-s0-00061
dh_line = dh_sm + (dh_th - dh_sm) * x  # f-s0-00061

# --- left panel: Yp ---
ax1.plot(x, yp_line, color='C0', lw=1.6, label=r'BBN prediction')
ax1.scatter(delta_neff_0, yp_sm, color='C0', s=45, zorder=5, label=r'SM anchor')  # f-s0-00005
ax1.scatter(delta_neff_1, yp_th, color='C1', s=55, marker='s', zorder=5, label=r'$\Delta N_{\rm eff}=1$ thermalized')  # f-s0-00061
ax1.scatter(delta_neff_1_alt, yp_th_alt, color='C1', s=40, marker='^', alpha=0.9)  # f-s0-00089
ax1.errorbar(delta_neff_0, yp_sm_alt, yerr=yp_sm_err, fmt='o', color='k', ecolor='k', capsize=3, ms=4)  # f-s0-00040
# observed Yp band
ax1.axhspan(yp_obs - yp_obs_err, yp_obs + yp_obs_err, color='gray', alpha=0.25, label=r'Observed $Y_{\rm p}$')  # f-s0-00040
ax1.axhline(yp_obs, color='gray', lw=1)  # f-s0-00040
# 95% thresholds
ax1.axvline(thresh_joint, color='k', ls='--', lw=1.2, label=r'Joint 95%')  # f-s0-00076
ax1.axvline(thresh_95, color='k', ls=':', lw=1.2, label=r'95% limit')  # f-s0-00089

ax1.set_xlabel(r'$\Delta N_{\rm eff}$')
ax1.set_ylabel(r'$Y_{\rm p}$ mass fraction')
ax1.set_xlim(-0.05, 1.1)
ax1.set_ylim(0.240, 0.265)
ax1.legend(fontsize=7, loc='upper left', frameon=True)

# --- right panel: D/H x 1e5 ---
ax2.plot(x, dh_line, color='C0', lw=1.6, label=r'BBN prediction')
ax2.scatter(delta_neff_0, dh_sm, color='C0', s=45, zorder=5, label=r'SM anchor')  # f-s0-00005
ax2.scatter(delta_neff_1, dh_th, color='C1', s=55, marker='s', zorder=5, label=r'$\Delta N_{\rm eff}=1$')  # f-s0-00061
ax2.scatter(delta_neff_1_alt, dh_th_alt, color='C1', s=40, marker='^', alpha=0.9)  # f-s0-00089
ax2.axvline(thresh_joint, color='k', ls='--', lw=1.2)  # f-s0-00076
ax2.axvline(thresh_95, color='k', ls=':', lw=1.2)  # f-s0-00089

ax2.set_xlabel(r'$\Delta N_{\rm eff}$')
ax2.set_ylabel(r'${\rm D/H} \times 10^{5}$')
ax2.set_ylim(2.2, 3.0)
ax2.legend(fontsize=7, loc='upper left', frameon=True)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
