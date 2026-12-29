import matplotlib.pyplot as plt
import numpy as np

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 4), sharey=False)

# --- Left panel: Omega_m (flat LCDM SN-only vs BAO-alone) ---
om_labels = ["Pantheon+\nSN-only", "DES-SN5YR\nSN-only", "Union3\nSN-only", "DESI DR2\nBAO-alone"]
om_x = np.arange(len(om_labels))

# SN-only flat LCDM Om (f-s0-00036)
om_pantheon = 0.3323  # f-s0-00036
om_pantheon_err = 0.0182  # f-s0-00036
om_des = 0.3526  # f-s0-00036
om_des_err = 0.0169  # f-s0-00036
om_union3_lcdm = 0.3577  # f-s0-00036
om_union3_lcdm_err = 0.0271  # f-s0-00036

# BAO-alone LCDM Om marginalised (f-s0-00246)
om_bao = 0.2978  # f-s0-00246
om_bao_err = 0.0086  # f-s0-00246

om_y = [om_pantheon, om_des, om_union3_lcdm, om_bao]
om_yerr = [om_pantheon_err, om_des_err, om_union3_lcdm_err, om_bao_err]
om_colors = ["#1f77b4", "#1f77b4", "#1f77b4", "#d62728"]

for i in range(len(om_x)):
    label = "SN-only" if i < 3 else "BAO-alone"
    ax1.errorbar(om_x[i], om_y[i], yerr=om_yerr[i], fmt="o", color=om_colors[i],
                 ecolor=om_colors[i], capsize=3, markersize=5, label=label if i in [0, 3] else "")

ax1.set_xticks(om_x)
ax1.set_xticklabels(om_labels, fontsize=7)
ax1.set_ylabel(r"$\Omega_{\rm m}$ (dimensionless)", fontsize=9)
ax1.set_xlabel("Dataset / model", fontsize=8)
ax1.tick_params(axis="y", labelsize=8)
ax1.grid(axis="y", alpha=0.2, linestyle="--")
ax1.legend(fontsize=7, loc="upper right", frameon=True)
ax1.set_ylim(0.24, 0.42)

# --- Right panel: w (flat wCDM) and w0, wa (Union3 SN-only w0wa) ---
w_labels = [r"P+ $w$", r"U3 $w_0$" + "\n(best)", r"U3 $w_a$" + "\n(best)", r"U3 $w_a$" + "\n(marg.)"]
w_x = np.arange(len(w_labels))

w_pantheon = -0.911  # f-s0-00036
w_pantheon_err = 0.151  # f-s0-00036

w0_union3 = -0.5845023992298137  # f-s0-00158

wa_union3_best = -3.6181  # f-s0-00158
wa_union3_marg = -2.893  # f-s0-00158
wa_union3_marg_err = 1.882  # f-s0-00158

# Plot w and w0/wa
ax2.errorbar(w_x[0], w_pantheon, yerr=w_pantheon_err, fmt="s", color="#1f77b4",
             ecolor="#1f77b4", capsize=3, markersize=5, label="SN-only $w$")
ax2.plot(w_x[1], w0_union3, marker="D", color="#9467bd", linestyle="None", markersize=6, label=r"Union3 $w_0$/$w_a$")
ax2.plot(w_x[2], wa_union3_best, marker="D", color="#9467bd", linestyle="None", markersize=6)
ax2.errorbar(w_x[3], wa_union3_marg, yerr=wa_union3_marg_err, fmt="D", color="#9467bd",
             ecolor="#9467bd", capsize=3, markersize=6)

ax2.set_xticks(w_x)
ax2.set_xticklabels(w_labels, fontsize=7)
ax2.set_ylabel(r"$w$, $w_0$, $w_a$ (dimensionless)", fontsize=9)
ax2.set_xlabel("SN-only dark energy", fontsize=8)
ax2.tick_params(axis="y", labelsize=8)
ax2.grid(axis="y", alpha=0.2, linestyle="--")
ax2.legend(fontsize=7, loc="lower left", frameon=True)
ax2.set_ylim(-6.2, 0.5)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
