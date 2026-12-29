import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(6.5, 4))  # figsize

# --- Fixed Omega_c h^2 branch (steep, z_eq free) ---
# N_eff values
neff_fixed_omch2 = np.array([
    3.044,  # f-s0-00022
    3.5,  # f-s0-00022
    3.544,  # f-s0-00048
    4.0,  # f-s0-00037
    4.044,  # f-s0-00048
    4.5,  # f-s0-00022
    5.044,  # f-s0-00016
])
# H0 values [km/s/Mpc] holding 100theta_*=1.0411 fixed, ombh2=0.02237 omch2=0.12
h0_fixed_omch2 = np.array([
    67.33,  # f-s0-00022
    72.75,  # f-s0-00022
    73.28,  # f-s0-00048
    78.7515,  # f-s0-00037
    79.2821,  # f-s0-00048
    84.8058,  # f-s0-00022
    91.46,  # f-s0-00016
])

# --- Fixed z_eq branch (equality-preserving, omch2 rescaled) ---
# N_eff values
neff_fixed_zeq = np.array([
    3.044,  # f-s0-00006
    5.0,  # f-s0-00006
    5.044,  # f-s0-00048
])
# H0 values [km/s/Mpc] holding 100theta_*=1.0411 fixed, z_eq=3403
h0_fixed_zeq = np.array([
    67.33,  # f-s0-00006
    76.9735,  # f-s0-00006
    77.18,  # f-s0-00048
])

# Plot branches
ax.plot(neff_fixed_omch2, h0_fixed_omch2, marker='o', color='C0', label=r'fixed $\Omega_c h^2$ ($z_{\rm eq}$ free)')
ax.plot(neff_fixed_zeq, h0_fixed_zeq, marker='s', color='C1', label=r'fixed $z_{\rm eq}$ ($\Omega_c h^2$ rescaled)')

# Planck and SH0ES H0 bands (literature reference for context)
# Planck central approx 67.33 km/s/Mpc from f-s0-00022 / f-s0-00006; band width illustrative
planck_center = 67.33  # f-s0-00022
planck_low = 66.79  # Planck 2018 illustrative
planck_high = 67.87  # Planck 2018 illustrative
ax.axhspan(planck_low, planck_high, color='gray', alpha=0.20, label=r'Planck $H_0$')
ax.axhline(planck_center, color='gray', linewidth=1.0, linestyle='--')

# SH0ES central approx 73.28 km/s/Mpc at N_eff=3.544 from f-s0-00048; band width illustrative
shoes_center = 73.28  # f-s0-00048
shoes_low = 72.24  # SH0ES illustrative
shoes_high = 74.32  # SH0ES illustrative
ax.axhspan(shoes_low, shoes_high, color='C3', alpha=0.18, label=r'SH0ES $H_0$')
ax.axhline(shoes_center, color='C3', linewidth=1.0, linestyle=':')

ax.set_xlabel(r'$N_{\rm eff}$')
ax.set_ylabel(r'$H_0$ [km s$^{-1}$ Mpc$^{-1}$]')
ax.set_xlim(3.0, 5.2)  # xlim
ax.set_ylim(65, 93)  # ylim
ax.legend(frameon=True, loc='upper left', fontsize=8)
ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
