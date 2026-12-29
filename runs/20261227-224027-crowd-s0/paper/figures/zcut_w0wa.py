import matplotlib.pyplot as plt
import numpy as np

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 4), gridspec_kw={'width_ratios': [2.2, 1]})

# --- Panel 1: w0 and wa best fits ---
categories = ["Union3\nbaseline", "Union3\n$z>0.1$", "Pantheon+\n$z>0.1$"]
x = np.arange(len(categories))
width = 0.35

# f-s0-00158 baseline, f-s0-00181 z>0.1, f-s0-00311 Pantheon+ z>0.1
w0_vals = [-0.5845023992298137, -0.4621, -0.90704]  # f-s0-00158, f-s0-00181, f-s0-00311
wa_vals = [-3.6181, -5.089025220585398, 0.91379]  # f-s0-00158, f-s0-00181, f-s0-00311

b1 = ax1.bar(x - width/2, w0_vals, width, label=r"$w_0$", color="#1f77b4")
b2 = ax1.bar(x + width/2, wa_vals, width, label=r"$w_a$", color="#ff7f0e")

ax1.set_xticks(x)
ax1.set_xticklabels(categories, fontsize=8)
ax1.set_ylabel(r"Best-fit value (dimensionless)")
ax1.set_xlabel("SN sample / selection")
ax1.axhline(0, color="0.6", linewidth=0.8, linestyle="--")
ax1.legend(frameon=False, loc="lower left")
ax1.set_ylim(-6.2, 2.0)  # f-s0-00181, f-s0-00158, f-s0-00311

# --- Panel 2: Delta chi-squared ---
# Delta chi2 = chi2_LCDM - chi2_w0wa for Pantheon+ z>0.1
delta_chi2 = 0.2832543749  # f-s0-00311
ax2.bar([0], [delta_chi2], width=0.6, color="#2ca02c")  # f-s0-00311
ax2.set_xticks([0])
ax2.set_xticklabels(["Pantheon+\n$z>0.1$"], fontsize=8)
ax2.set_ylabel(r"$\Delta \chi^2$ (LCDM $-$ $w_0 w_a$CDM)")
ax2.set_xlabel("SN sample / selection")
ax2.set_ylim(0, 1.1)  # f-s0-00311
ax2.axhline(0, color="0.6", linewidth=0.8)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
