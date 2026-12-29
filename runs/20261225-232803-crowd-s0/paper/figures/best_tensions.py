import matplotlib.pyplot as plt
import numpy as np

# data from findings (values with comments indicate source finding)
n_eff_meas = 6.2  # f-s0-00001
dh_meas = 8.33  # f-s0-00002
yp_meas = 4.19  # f-s0-00011
n_eff_theory = 6.20  # f-s0-00084
yp_theory = 4.18  # f-s0-00084
dh_theory = 3.7253  # f-s0-00084
delta_chi2_val = 23.1  # f-s0-00011

# for consistency, also note that N_eff 6.2 appears as 6.2 in f-s0-00011 synthesis

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 4), gridspec_kw={'width_ratios': [3, 1]})

categories = [r'$N_{\rm eff}$', r'$Y_{\rm p}$', r'D/H']
x = np.arange(len(categories))
width = 0.35

# order: N_eff, Yp, D/H to match caption phrasing
meas_vals = [n_eff_meas, yp_meas, dh_meas]
theory_vals = [n_eff_theory, yp_theory, dh_theory]

bars1 = ax1.bar(x - width/2, meas_vals, width, label='Meas. error only', color='#4477AA', edgecolor='black', linewidth=0.6)
bars2 = ax1.bar(x + width/2, theory_vals, width, label='With theory errors', color='#CC6677', edgecolor='black', linewidth=0.6)

ax1.set_xticks(x)
ax1.set_xticklabels(categories)
ax1.set_ylabel(r'Gaussian pull ($\sigma$)')
ax1.set_ylim(0, 9.5)
ax1.grid(axis='y', alpha=0.3, linestyle='--')
ax1.legend(loc='upper left', fontsize=8, frameon=True)

# joint BBN Delta chi2 panel (separate y scale)
ax2.bar(0, delta_chi2_val, width=0.6, color='#117733', edgecolor='black', linewidth=0.6)
ax2.set_xticks([0])
ax2.set_xticklabels(['Joint\nBBN'])
ax2.set_ylabel(r'$\Delta \chi^2$')
ax2.set_ylim(0, 26)
ax2.grid(axis='y', alpha=0.3, linestyle='--')

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
