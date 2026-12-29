import matplotlib.pyplot as plt
import numpy as np

# Data for median M500 ratio B/A
pairs = [
    "PSZ2/eRASS1",
    "PSZ2/SPT-SZ",
    "ACT/SPT-SZ",
    "ACT/eRASS1",
    "eRASS1/SPT-SZ",
]

# Median ratios B/A (dimensionless)
medians = np.array([
    0.7641237371889972,  # f-s0-00480
    0.8269235758576852,  # f-s0-00307
    0.9788176283783482,  # f-s0-00238
    0.9568144171548341,  # f-s0-00425
    0.947220804501197,   # f-s0-00310
])

# Bootstrap errors on median
bootstrap_err = np.array([
    0.014,   # f-s0-00480
    0.0264,  # f-s0-00307
    0.012,   # f-s0-00238
    0.008,   # f-s0-00425
    0.0142,  # f-s0-00310
])

# ln-scatter (log-normal scatter of ratio)
ln_scatter = np.array([
    0.212,   # f-s0-00480
    0.2835,  # f-s0-00307
    0.157,   # f-s0-00238
    0.279,   # f-s0-00425
    0.256,   # f-s0-00310
])

# Convert ln-scatter to asymmetric interval in linear ratio: median * exp(+-sigma_ln)
lower_scatter = medians - medians * np.exp(-ln_scatter)
upper_scatter = medians * np.exp(ln_scatter) - medians
scatter_err = np.vstack((lower_scatter, upper_scatter))

fig, ax = plt.subplots(figsize=(6.5, 4))

x = np.arange(len(pairs))

# Reference line at unity
ax.axhline(1.0, color="k", linestyle="--", linewidth=1, alpha=0.6, zorder=0)

# Log-scatter interval (broad, light)
ax.errorbar(
    x, medians,
    yerr=scatter_err,
    fmt="none",
    ecolor="#bbbbbb",
    elinewidth=3,
    capsize=0,
    capthick=0,
    zorder=1,
    label=r"$\ln$-scatter",
)

# Bootstrap errors (narrow, dark)
ax.errorbar(
    x, medians,
    yerr=bootstrap_err,
    fmt="o",
    color="black",
    ecolor="black",
    elinewidth=1.2,
    capsize=4,
    capthick=1.2,
    markersize=5,
    markerfacecolor="white",
    markeredgecolor="black",
    markeredgewidth=1.0,
    zorder=3,
    label="Bootstrap error",
)

ax.set_xticks(x)
ax.set_xticklabels(pairs)
plt.setp(ax.get_xticklabels(), rotation=30, ha="right")

ax.set_xlabel(r"Catalogue pair $B/A$")
ax.set_ylabel(r"Median $M_{500}$ ratio $B/A$ (dimensionless)")
ax.set_ylim(0.5, 1.32)
ax.set_xlim(-0.5, len(pairs) - 0.5)
ax.legend(frameon=True, loc="upper left", fontsize=8)
ax.grid(axis="y", alpha=0.2, linestyle=":")

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
