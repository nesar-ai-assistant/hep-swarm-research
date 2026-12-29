import matplotlib.pyplot as plt
import numpy as np

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 4))  # figsize approx (6.5,4)

# Planck 2018 measurement used for tension
planck_neff = 2.99  # f-s0-00040
planck_sigma = 0.17  # f-s0-00040

# --- Left panel: Gaussian tension vs N_eff ---
# N_eff values
n_eff_low = 3.084  # f-s0-00142  # corresponds to Delta N_eff = 0.03981
n_eff_0324 = 3.368  # f-s0-00255
n_eff_0398 = 3.442  # f-s0-00255
n_eff_full = 4.044  # f-s0-00020

# Gaussian tensions vs Planck (sigma)
tension_low = 0.55  # f-s0-00142  # (3.084-2.99)/0.17, N_eff consistent with Planck
tension_0324 = 2.22  # f-s0-00255
tension_0398 = 2.6588  # f-s0-00255
tension_full = 6.2  # f-s0-00020

# Planck 1-sigma band
ax1.axvspan(planck_neff - planck_sigma, planck_neff + planck_sigma, color='0.85', zorder=0)  # f-s0-00040
ax1.axvline(planck_neff, color='0.6', linestyle='--', linewidth=1)  # f-s0-00040

ax1.plot([n_eff_low, n_eff_0324, n_eff_0398, n_eff_full],
         [tension_low, tension_0324, tension_0398, tension_full],
         marker='o', color='#1f77b4', linewidth=1.5, markersize=5, label=r'$\Delta N_{\rm eff}$ points')

ax1.set_xlabel(r'$N_{\rm eff}$')
ax1.set_ylabel(r'Gaussian tension vs Planck ($\sigma$)')
ax1.set_ylim(0, 7.0)  # f-s0-00020
ax1.set_xlim(2.7, 4.3)  # f-s0-00040
ax1.legend(frameon=False, loc='upper left', fontsize=7)

# --- Right panel: BBN Delta chi^2 vs sterile mixing ---
# sin^2 2theta
mix_low = 1e-4  # f-s0-00142
mix_mid = 0.001  # f-s0-00139
mix_full = 0.42  # f-s0-00020

# BBN Delta chi^2 vs SM
dchi2_low = -0.46  # f-s0-00142
dchi2_mid = 0.62  # f-s0-00139
dchi2_full = 23.1  # f-s0-00020

# also Delta N_eff for reference
dneff_low = 0.03981  # f-s0-00142
dneff_mid = 0.398  # f-s0-00139
dneff_full = 1.0  # f-s0-00020

ax2.axhline(0, color='0.6', linestyle='--', linewidth=1)  # f-s0-00020  # SM reference
ax2.plot([mix_low, mix_mid, mix_full],
         [dchi2_low, dchi2_mid, dchi2_full],
         marker='s', color='#d62728', linewidth=1.5, markersize=5, label=r'BBN $\Delta\chi^2$')

ax2.set_xscale('log')
ax2.set_xlabel(r'$\sin^2 2\theta$')
ax2.set_ylabel(r'BBN $\Delta\chi^2$ vs SM')
ax2.set_ylim(-2, 26)  # f-s0-00020
ax2.set_xlim(5e-5, 1)  # f-s0-00142
ax2.legend(frameon=False, loc='upper left', fontsize=7)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
