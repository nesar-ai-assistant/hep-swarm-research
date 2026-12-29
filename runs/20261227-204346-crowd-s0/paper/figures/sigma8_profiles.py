import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(6.5, 4))

# Categories and values from findings
catalogues = ["PSZ2", "eRASS1", "SPT-SZ", "ACT DR6", "SPT-ECS"]
x = np.arange(len(catalogues))

sigma8 = [
    0.7215,  # f-s0-00393
    0.763,  # f-s0-00224
    0.7635,  # f-s0-00297
    0.7684921921347746,  # f-s0-00459
    0.7593043481156051,  # f-s0-00475
]
sigma8_err = [
    0.0038,  # f-s0-00393
    0.003,  # f-s0-00224
    0.0057,  # f-s0-00297
    0.00211,  # f-s0-00459
    0.00552,  # f-s0-00475
]

# Poisson best-fit sigma8 points with 1-sigma Poisson errors
ax.errorbar(
    x,
    sigma8,
    yerr=sigma8_err,
    fmt="o",
    color="black",
    ecolor="black",
    capsize=3,
    markersize=5,
    label=r"Poisson $\sigma_8$ (no selection/scatter)",
)

# Planck CMB reference value shown in findings as comparison cosmology
planck_sigma8 = 0.811  # f-s0-00224
ax.axhline(planck_sigma8, color="tab:red", linestyle="--", linewidth=1.2, label=r"Planck CMB $\sigma_8=0.811$")
# also quoted as 0.8 in fixed-background scans
# planck_alt = 0.8  # f-s0-00297

ax.set_xticks(x)
ax.set_xticklabels(catalogues, rotation=30, ha="right")
ax.set_ylabel(r"$\sigma_8$ (fixed Planck background, no selection correction)")
ax.set_xlabel("Catalogue")
ax.set_ylim(0.70, 0.835)
ax.set_xlim(-0.4, 4.4)
ax.legend(frameon=True, loc="lower right", fontsize=8)
ax.grid(axis="y", alpha=0.3, linestyle=":")

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
