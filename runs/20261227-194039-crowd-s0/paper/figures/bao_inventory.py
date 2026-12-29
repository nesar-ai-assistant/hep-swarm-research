import matplotlib.pyplot as plt
import numpy as np

# Data from findings
compilations = ["Pantheon+", "DES-SN5YR", "Union3", "DES-Dovekie"]

# BAO block: identical for every SN compilation
bao_counts = [
    13.0,  # f-s0-00014
    13.0,  # f-s0-00054
    13.0,  # f-s0-00120
    13.0,  # f-s0-00014
]

# SN baseline sizes per compilation
sn_counts = [
    1590.0,  # f-s0-00065
    1829.0,  # f-s0-00065
    22.0,  # f-s0-00065
    1820.0,  # f-s0-00065
]

# Also staged: 4 compilations total  # f-s0-00065 -> 4.0 compilations (with SNe / nodes per compilation)

x = np.arange(len(compilations))

fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(6.5, 4), sharex=False,
                               gridspec_kw={"width_ratios": [1, 1.15], "wspace": 0.35})

# Left panel: identical BAO block
color_bao = "#1f77b4"
ax0.bar(x, bao_counts, color=color_bao, width=0.6)
ax0.set_xticks(x)
ax0.set_xticklabels(compilations, fontsize=8)
ax0.set_ylabel("Number of BAO distance measurements")
ax0.set_xlabel("SN compilation")
ax0.set_ylim(0, 16)
ax0.set_yticks([0, 5, 10, 13])
ax0.grid(axis="y", linestyle=":", alpha=0.6)
ax0.tick_params(axis="x", labelsize=8)

# Right panel: SN Hubble diagram sizes
color_sn = "#ff7f0e"
ax1.bar(x, sn_counts, color=color_sn, width=0.6)
ax1.set_xticks(x)
ax1.set_xticklabels(compilations, fontsize=8)
ax1.set_ylabel("Number of SNe / nodes")
ax1.set_xlabel("SN compilation")
ax1.set_ylim(0, 2100)
ax1.grid(axis="y", linestyle=":", alpha=0.6)
ax1.tick_params(axis="x", labelsize=8)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
