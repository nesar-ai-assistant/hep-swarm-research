import matplotlib.pyplot as plt
import numpy as np

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 4), sharex=True)

# --- theoretical BBN predictions vs Delta N_eff ---
# PRIMAT 2021 at fixed Omega_b h^2 = 0.02237
delta_primat = [
    -1,  # f-s0-00215
    0,  # f-s0-00009
    0.5,  # f-s0-00277
    1.0,  # f-s0-00215
]
yp_primat = [
    0.232573,  # f-s0-00215
    0.247187,  # f-s0-00009
    0.253721,  # f-s0-00277
    0.259828,  # f-s0-00215
]
# D/H in 1e-5 units: 10^5 D/H
dh_primat = [
    2.11184,  # f-s0-00215
    2.44826,  # f-s0-00009
    2.61517,  # f-s0-00277
    2.78143,  # f-s0-00220
]

# PRyMordial scan endpoints -1 to +2 at fixed Omega_b h^2 = 0.02237
delta_pry = [
    -1,  # f-s0-00193
    2,  # f-s0-00193
]
yp_pry = [
    0.2323,  # f-s0-00193
    0.2707,  # f-s0-00193
]
dh_pry = [
    2.1092,  # f-s0-00193
    3.1000,  # f-s0-00193
]

# --- observed primordial abundances (Aver Yp, Cooke D/H) ---
yp_obs = 0.2453  # f-s0-00193
yp_err = 0.0034  # f-s0-00193
dh_obs = 2.527  # f-s0-00193
dh_err = 0.030  # f-s0-00193

# Left panel: Yp
ax1.plot(delta_primat, yp_primat, marker='o', color='C0', linewidth=1.6, label=r'PRIMAT 2021')
ax1.plot(delta_pry, yp_pry, marker='s', color='C0', linestyle='--', linewidth=1.2, alpha=0.8, label=r'PRyMordial')
ax1.axhspan(yp_obs - yp_err, yp_obs + yp_err, color='C1', alpha=0.25, label='Aver+')
ax1.axhline(yp_obs, color='C1', linewidth=1.2)  # f-s0-00193
ax1.axvline(0, color='k', linestyle=':', linewidth=1)  # f-s0-00009
ax1.set_xlabel(r'$\Delta N_{\rm eff}$')
ax1.set_ylabel(r'$Y_{\rm p}$ (mass fraction)')
ax1.set_xlim(-1.1, 2.1)
ax1.set_ylim(0.23, 0.275)
ax1.legend(frameon=True, fontsize=7, loc='upper left')
ax1.tick_params(labelsize=8)

# Right panel: D/H  (10^5 D/H)
ax2.plot(delta_primat, dh_primat, marker='o', color='C0', linewidth=1.6, label=r'PRIMAT 2021')
ax2.plot(delta_pry, dh_pry, marker='s', color='C0', linestyle='--', linewidth=1.2, alpha=0.8, label=r'PRyMordial')
ax2.axhspan(dh_obs - dh_err, dh_obs + dh_err, color='C2', alpha=0.25, label='Cooke+')
ax2.axhline(dh_obs, color='C2', linewidth=1.2)  # f-s0-00193
ax2.axvline(0, color='k', linestyle=':', linewidth=1)  # f-s0-00009
ax2.set_xlabel(r'$\Delta N_{\rm eff}$')
ax2.set_ylabel(r'$10^{5}\,{\rm D/H}$')
ax2.set_ylim(2.0, 3.25)
ax2.legend(frameon=True, fontsize=7, loc='upper left')
ax2.tick_params(labelsize=8)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
