import matplotlib.pyplot as plt

# data at fixed 100*theta_* = 1.04110 and fixed z_eq, BBN-consistent Y_He
fig, axs = plt.subplots(1, 4, figsize=(10, 3.8), sharex=True)

# --- H0 panel ---
neff_h0 = [
    2.82,   # f-s0-00172
    3.044,  # f-s0-00069
    3.16,   # f-s0-00172
    4.0,    # f-s0-00207
    4.044,  # f-s0-00069
]
h0_vals = [
    66.2028,  # f-s0-00172
    67.3339,  # f-s0-00069
    67.9305,  # f-s0-00172
    72.1515,  # f-s0-00207
    72.368,   # f-s0-00069
]
ax = axs[0]
ax.plot(neff_h0, h0_vals, marker='o', linestyle='-', color='C0', ms=4)
ax.set_xlabel(r'$N_{\rm eff}$')
ax.set_ylabel(r'$H_0$ [km s$^{-1}$ Mpc$^{-1}$]')
ax.grid(True, alpha=0.3)

# --- H0 * r_drag panel ---
neff_h0rd = [
    3.044,  # f-s0-00273
    4.0,    # f-s0-00273
]
h0rd_vals = [
    9904.904,  # f-s0-00273
    9979.281,  # f-s0-00273
]
# prior error on H0*r_drag (same finding)
h0rd_err = [
    79.404,  # f-s0-00273
    79.404,  # f-s0-00273
]
ax = axs[1]
ax.errorbar(neff_h0rd, h0rd_vals, yerr=h0rd_err, fmt='o-', color='C1', ms=4, capsize=3, elinewidth=1)
ax.set_xlabel(r'$N_{\rm eff}$')
ax.set_ylabel(r'$H_0 r_{\rm drag}$ [km s$^{-1}$]')
ax.grid(True, alpha=0.3)

# --- r_drag panel ---
neff_rd = [
    2.82,   # f-s0-00172
    3.044,  # f-s0-00069
    3.16,   # f-s0-00172
    4.0,    # f-s0-00207
    4.044,  # f-s0-00069
]
rd_vals = [
    149.4105,  # f-s0-00172
    147.1013,  # f-s0-00069
    145.9463,  # f-s0-00172
    138.3101,  # f-s0-00207
    137.9417,  # f-s0-00069
]
ax = axs[2]
ax.plot(neff_rd, rd_vals, marker='o', linestyle='-', color='C2', ms=4)
ax.set_xlabel(r'$N_{\rm eff}$')
ax.set_ylabel(r'$r_{\rm drag}$ [Mpc]')
ax.grid(True, alpha=0.3)

# --- Omega_m panel ---
neff_om = [
    3.044,  # f-s0-00273
    4.0,    # f-s0-00273
]
om_vals = [
    0.314015,  # f-s0-00273
    0.308588,  # f-s0-00273
]
om_err = [
    0.0073,  # f-s0-00273
    0.0073,  # f-s0-00273
]
ax = axs[3]
ax.errorbar(neff_om, om_vals, yerr=om_err, fmt='o-', color='C3', ms=4, capsize=3, elinewidth=1)
ax.set_xlabel(r'$N_{\rm eff}$')
ax.set_ylabel(r'$\Omega_{\rm m}$')
ax.grid(True, alpha=0.3)

for a in axs:
    a.set_xlim(2.7, 4.2)  # not a finding value

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
