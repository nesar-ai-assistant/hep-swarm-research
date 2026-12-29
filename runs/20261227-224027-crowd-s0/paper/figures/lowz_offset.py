import matplotlib.pyplot as plt
import numpy as np

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 4), sharey=False)

# ---- Left panel: SN Hubble residual offset low - high (z=0.1 split) ----
# full-covariance values
y_pantheon_full = 0.01030  # f-s0-00315
y_pantheon_full_err = 0.01048  # f-s0-00315
y_des5_full = 0.03499  # f-s0-00315
y_des5_full_err = 0.01168  # f-s0-00315
y_dovekie_full_a = 0.02478  # f-s0-00315
y_dovekie_full_a_err = 0.01196  # f-s0-00315
y_dovekie_full_b = 0.03318  # f-s0-00323
y_dovekie_full_b_err = 0.0120  # f-s0-00323

labels1 = ['Pantheon+', 'DES-SN5YR', 'DES-Dovekie']
x1 = np.arange(len(labels1))

ax1.errorbar(x1[0], y_pantheon_full, yerr=y_pantheon_full_err, fmt='o', color='#1f77b4', capsize=3, markersize=5, label='full covariance')
ax1.errorbar(x1[1], y_des5_full, yerr=y_des5_full_err, fmt='o', color='#1f77b4', capsize=3, markersize=5)
# two DES-Dovekie estimates at same compilation, slight x offset for visibility
ax1.errorbar(2 - 0.08, y_dovekie_full_a, yerr=y_dovekie_full_a_err, fmt='s', color='#1f77b4', capsize=3, markersize=5)
ax1.errorbar(2 + 0.08, y_dovekie_full_b, yerr=y_dovekie_full_b_err, fmt='D', color='#d62728', capsize=3, markersize=5)

ax1.axhline(0, color='gray', linewidth=0.8, linestyle='--')
ax1.set_xticks(x1)
ax1.set_xticklabels(labels1, rotation=30, ha='right')
ax1.set_ylabel(r'$\Delta \mu$ low$-$high (mag)')
ax1.set_xlabel('Compilation')
# keep y range to show error bars and zero
ax1.set_ylim(-0.02, 0.065)

# ---- Right panel: population Tripp term 0.15*Delta(x1) - 3*Delta(c) ----
y_pantheon_tripp_05 = -0.151  # f-s0-00069
y_des5_tripp_05 = 0.049  # f-s0-00069
y_pantheon_tripp_10 = -0.13934  # f-s0-00192
y_pantheon_tripp_10_err = 0.0165  # f-s0-00192

labels2 = ['Pantheon+', 'DES-SN5YR']
x2 = np.arange(len(labels2))

# z = 0.05 split
ax2.scatter(0 - 0.1, y_pantheon_tripp_05, marker='o', color='#2ca02c', s=45, label=r'$z=0.05$ split')
ax2.scatter(1 - 0.1, y_des5_tripp_05, marker='o', color='#2ca02c', s=45)
# z = 0.10 split (Pantheon+ only with error bar)
ax2.errorbar(0 + 0.1, y_pantheon_tripp_10, yerr=y_pantheon_tripp_10_err, fmt='s', color='#ff7f0e', capsize=3, markersize=5, label=r'$z=0.1$ split')

ax2.axhline(0, color='gray', linewidth=0.8, linestyle='--')
ax2.set_xticks(x2)
ax2.set_xticklabels(labels2, rotation=30, ha='right')
ax2.set_ylabel(r'Population Tripp term $0.15\Delta x_1-3\Delta c$ (mag)')
ax2.set_xlabel('Compilation')
ax2.set_ylim(-0.18, 0.09)
ax2.legend(frameon=False, loc='lower left', fontsize=7)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
