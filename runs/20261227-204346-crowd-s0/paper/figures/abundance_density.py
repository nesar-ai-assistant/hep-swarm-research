import matplotlib.pyplot as plt
import numpy as np

fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(6.5, 4), sharex=False)

surveys = ["PSZ2", "ACT DR6", "SPT-SZ", "SPT-ECS", "eRASS1", "eRASS1\ncosmo"]
x = np.arange(len(surveys))
width = 0.35

raw_3 = np.array([
    884,  # f-s0-00087
    4158,  # f-s0-00087
    507,  # f-s0-00087
    446,  # f-s0-00087
    2680,  # f-s0-00087
    1897,  # f-s0-00087
], dtype=float)

raw_5 = np.array([
    489,  # f-s0-00227
    876,  # f-s0-00227
    128,  # f-s0-00227
    136,  # f-s0-00227
    np.nan,
    679,  # f-s0-00227
], dtype=float)

dens_3 = np.array([
    0.0256,  # f-s0-00464
    0.255,  # f-s0-00464
    0.203,  # f-s0-00464
    0.161,  # f-s0-00464
    0.204,  # f-s0-00464
    0.148,  # f-s0-00464
], dtype=float)

dens_5 = np.array([
    0.0142,  # f-s0-00227
    0.0538,  # f-s0-00227
    0.0512,  # f-s0-00227
    0.0491,  # f-s0-00227
    np.nan,
    0.0531,  # f-s0-00227
], dtype=float)

ax0.bar(x - width/2, raw_3, width, label=r"$M_{500c} > 3\times10^{14}\,M_{\odot}$", color="#4C78A8", edgecolor="black", linewidth=0.6)
ax0.bar(x + width/2, raw_5, width, label=r"$M_{500c} > 5\times10^{14}\,M_{\odot}$", color="#F58518", edgecolor="black", linewidth=0.6)

ax1.bar(x - width/2, dens_3, width, label=r"$M_{500c} > 3\times10^{14}\,M_{\odot}$", color="#4C78A8", edgecolor="black", linewidth=0.6)
ax1.bar(x + width/2, dens_5, width, label=r"$M_{500c} > 5\times10^{14}\,M_{\odot}$", color="#F58518", edgecolor="black", linewidth=0.6)

for ax in (ax0, ax1):
    ax.set_xticks(x)
    ax.set_xticklabels(surveys, rotation=30, ha="right", fontsize=8)
    ax.set_xlabel("Survey", fontsize=9)
    ax.grid(axis="y", linestyle="--", alpha=0.5, linewidth=0.6)
    ax.tick_params(axis="y", labelsize=8)
    ax.tick_params(axis="x", labelsize=8)

ax0.set_ylabel("Number of clusters", fontsize=9)
ax1.set_ylabel(r"Surface density (clusters deg$^{-2}$)", fontsize=9)

ax0.set_ylim(0, 5000)
ax1.set_ylim(0, 0.32)

handles, labels = ax0.get_legend_handles_labels()
fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 1.03), ncol=2, fontsize=8, frameon=False)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
