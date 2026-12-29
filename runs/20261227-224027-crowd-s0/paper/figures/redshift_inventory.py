import matplotlib.pyplot as plt
import numpy as np

# Data from findings
labels_counts = ["Pantheon+", "DES-SN5YR", "DES-Dovekie", "Union3", "DESI DR2 BAO"]
counts = [
    1590,  # f-s0-00025
    1829,  # f-s0-00025
    1820,  # f-s0-00025
    22,  # f-s0-00025
    13,  # f-s0-00027
]

labels_z = ["Pantheon+", "DES-SN5YR", "DES-Dovekie", "Union3"]
zmins = [
    0.0102,  # f-s0-00025
    0.0251,  # f-s0-00025
    0.0251,  # f-s0-00025
    0.05,  # f-s0-00025
]
zmaxs = [
    2.261,  # f-s0-00025
    1.121,  # f-s0-00025
    1.144,  # f-s0-00025
    2.263,  # f-s0-00025
]
zmeds = [
    0.185,  # f-s0-00199
    0.484,  # f-s0-00199
    0.480,  # f-s0-00199
    0.60,  # f-s0-00199
]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 4), gridspec_kw={"width_ratios": [1, 1.15]})

# Left: sample size
x_pos = np.arange(len(labels_counts))
bars = ax1.bar(x_pos, counts, color=["C0", "C0", "C0", "C0", "C3"], edgecolor="black", linewidth=0.6)
ax1.set_xticks(x_pos)
ax1.set_xticklabels(labels_counts, rotation=30, ha="right", fontsize=7)
ax1.set_ylabel("Sample size (count)")
ax1.set_xlabel("Compilation")
ax1.set_yscale("log")
ax1.grid(axis="y", alpha=0.3, linestyle="--")
ax1.tick_params(axis="both", labelsize=7)

# Right: redshift coverage
y_pos = np.arange(len(labels_z))
for i in range(len(labels_z)):
    ax2.plot([zmins[i], zmaxs[i]], [y_pos[i], y_pos[i]], color="C0", linewidth=3, solid_capstyle="round", label="Span ($z_{\\min}$--$z_{\\max}$)" if i == 0 else "")
    ax2.scatter(zmeds[i], y_pos[i], color="C1", s=36, zorder=5, edgecolor="black", linewidth=0.5, label="Median $z$" if i == 0 else "")

ax2.set_yticks(y_pos)
ax2.set_yticklabels(labels_z, fontsize=7)
ax2.set_xlabel("Redshift $z$")
ax2.set_xscale("log")
ax2.grid(axis="x", alpha=0.3, linestyle="--")
ax2.tick_params(axis="both", labelsize=7)
ax2.legend(loc="lower right", fontsize=6, frameon=True, handlelength=1.5)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
