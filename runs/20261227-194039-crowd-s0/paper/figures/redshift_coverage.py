import matplotlib.pyplot as plt
import numpy as np

# Data from findings
compilations = ["Pantheon+", "DES-SN5YR", "DES-Dovekie", "Union3"]

counts = [
    1590,  # f-s0-00023
    1829,  # f-s0-00023
    1820,  # f-s0-00023
    22,  # f-s0-00023
]

z_mins = [
    0.01016,  # f-s0-00051
    0.02509,  # f-s0-00051
    0.02509,  # f-s0-00051
    0.05,  # f-s0-00051
]

z_maxs = [
    2.26137,  # f-s0-00051
    1.12132,  # f-s0-00051
    1.14418,  # f-s0-00051
    2.26226,  # f-s0-00051
]

low_z_threshold = 0.05  # f-s0-00051

fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(6.5, 4), sharex=False, gridspec_kw={"width_ratios": [1, 1.15]})

x = np.arange(len(compilations))
bar_colors = ["#4C78A8", "#72B66F", "#E45756", "#79706E"]

# Panel 1: Sample size
ax0.bar(x, counts, color=bar_colors, edgecolor="black", linewidth=0.7, zorder=3)
ax0.set_xticks(x)
ax0.set_xticklabels(compilations, fontsize=8)
ax0.set_xlabel("Compilation", fontsize=9)
ax0.set_ylabel("Number of SNe", fontsize=9)
ax0.set_ylim(0, 2100)  # margin for labels
ax0.grid(axis="y", linestyle=":", alpha=0.6, zorder=0)
ax0.tick_params(labelsize=8)

# annotate counts on top of bars
for i, c in enumerate(counts):
    ax0.text(x[i], c + 45, str(c), ha="center", va="bottom", fontsize=7)

# Panel 2: Redshift coverage
for i in range(len(compilations)):
    # vertical span
    ax1.plot([x[i], x[i]], [z_mins[i], z_maxs[i]], color=bar_colors[i], linewidth=3, solid_capstyle="round", zorder=3)
    ax1.scatter([x[i], x[i]], [z_mins[i], z_maxs[i]], color=bar_colors[i], edgecolor="black", linewidth=0.6, s=28, zorder=4)

# low-z anchor reference
ax1.axhline(low_z_threshold, color="gray", linestyle="--", linewidth=1, alpha=0.9, label="$z=0.05$ anchor", zorder=2)

ax1.set_xticks(x)
ax1.set_xticklabels(compilations, fontsize=8)
ax1.set_xlabel("Compilation", fontsize=9)
ax1.set_ylabel("Redshift $z$", fontsize=9)
ax1.set_ylim(0, 2.5)  # redshift range
ax1.set_yticks([0, 0.5, 1.0, 1.5, 2.0, 2.5])
ax1.grid(axis="y", linestyle=":", alpha=0.6, zorder=0)
ax1.tick_params(labelsize=8)
ax1.legend(frameon=True, fontsize=7, loc="upper right", handlelength=1.5)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
