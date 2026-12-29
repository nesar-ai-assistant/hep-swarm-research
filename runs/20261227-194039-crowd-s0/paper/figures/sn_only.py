import matplotlib.pyplot as plt

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 4), gridspec_kw={'width_ratios': [1, 1.25]})

# --- numbers from findings ---
w0_marg = -0.918  # f-s0-00142
w0_lcdm = -1  # f-s0-00142
wa_lcdm = 0  # f-s0-00142
wa_sigma = 1.7  # f-s0-00142

chi2_des = 1632.257708582714  # f-s0-00153
n_des = 1829  # f-s0-00153
om_des = 0.4668  # f-s0-00153
w0_des = -0.5619  # f-s0-00153
wa_des = -6.0  # f-s0-00153

chi2_edge = 1402.397  # f-s0-00167
n_edge = 1590  # f-s0-00167
om_edge = 0.05  # f-s0-00167
w0_edge = -0.6932  # f-s0-00167
wa_edge = 0.7361  # f-s0-00167

chi2_std = 1402.3968  # f-s0-00262
n_std = 1590  # f-s0-00262
om_std = 0.17624  # f-s0-00262
w0_std = -0.79798  # f-s0-00262
wa_std = 0.57197  # f-s0-00262

# left panel: chi2 minima
labels = ['Pantheon+\nstandard', 'Pantheon+\nedge', 'DES-SN5YR']
chi2_vals = [chi2_std, chi2_edge, chi2_des]
colors = ['#1f77b4', '#aec7e8', '#ff7f0e']
ax1.bar([0, 1, 2], chi2_vals, color=colors, edgecolor='black', linewidth=0.6)
ax1.set_xticks([0, 1, 2])
ax1.set_xticklabels(labels, fontsize=7)
ax1.set_ylabel(r'$\chi^2_{\rm min}$')
ax1.set_xlabel('SN sample (full covariance)')
ax1.set_ylim(1350, 1700)
ax1.grid(axis='y', alpha=0.3, linestyle='--')

# right panel: w0 vs wa best fits compared to LCDM
ax2.scatter(w0_lcdm, wa_lcdm, marker='*', s=120, color='black', label=r'$\Lambda$CDM', zorder=5)  # f-s0-00142
ax2.scatter(w0_std, wa_std, s=60, color='#1f77b4', edgecolors='black', linewidth=0.6, label='Pantheon+ standard')  # f-s0-00262
ax2.scatter(w0_edge, wa_edge, s=60, color='#aec7e8', edgecolors='black', linewidth=0.6, label='Pantheon+ edge')  # f-s0-00167
ax2.scatter(w0_des, wa_des, s=60, color='#ff7f0e', edgecolors='black', linewidth=0.6, label='DES-SN5YR')  # f-s0-00153
ax2.errorbar(w0_marg, wa_lcdm, yerr=wa_sigma, fmt='D', ms=5, mfc='white', mec='black', ecolor='gray', capsize=3, label='Pantheon+ marg.')  # f-s0-00142

ax2.set_xlabel(r'$w_0$')
ax2.set_ylabel(r'$w_a$')
ax2.set_xlim(-1.15, -0.4)
ax2.set_ylim(-6.6, 1.6)
ax2.axhline(0, color='black', linewidth=0.6, linestyle='--', alpha=0.5)  # f-s0-00142
ax2.axvline(-1, color='black', linewidth=0.6, linestyle='--', alpha=0.5)  # f-s0-00142
ax2.grid(alpha=0.3, linestyle='--')
ax2.legend(fontsize=6, loc='upper right', frameon=True, handletextpad=0.4, borderpad=0.4)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
