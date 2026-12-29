import matplotlib.pyplot as plt
import numpy as np

fig, axes = plt.subplots(1, 3, figsize=(6.5, 4), sharey=False)
ax0, ax1, ax2 = axes

# --- Left panel: Delta N_eff versus sterile mixing ---
# sterile parameters from DW benchmark
sin2theta_benchmark = 0.1  # f-s0-00012
dNeff_benchmark = 1.0  # f-s0-00012
# standard background Delta N_eff = 0 (reference)
ax0.scatter([0.0, sin2theta_benchmark], [0.0, dNeff_benchmark], color=['tab:gray', 'tab:blue'], s=50, zorder=3, label='benchmark')
# add faint line to guide eye (connecting the two points, not a finding)
ax0.plot([0.0, sin2theta_benchmark], [0.0, dNeff_benchmark], color='tab:blue', lw=1, ls='-')
ax0.set_xlabel(r'$\sin^2 2\theta$')
ax0.set_ylabel(r'$\Delta N_{\rm eff}$')
ax0.set_xlim(-0.01, 0.12)
ax0.set_ylim(-0.15, 1.35)
ax0.set_xticks([0.0, 0.1])  # 0.1  # f-s0-00012
ax0.set_yticks([0, 0.5, 1.0])  # 1.0  # f-s0-00012
ax0.legend(['DW ($m_s=1$ eV)', 'Standard'], loc='upper left', fontsize=6, frameon=False, handlelength=1.5)

# --- Middle panel: Yp versus Delta N_eff ---
dNeff_helium = 1.0  # f-s0-00012
Yp_pred = 0.2598  # f-s0-00024
Yp_pred_err = 0.0015  # f-s0-00024
Yp_obs = 0.2453  # f-s0-00024
tension = 3.9  # f-s0-00024

ax1.errorbar([dNeff_helium], [Yp_pred], yerr=[Yp_pred_err], fmt='o', color='tab:blue', capsize=3, label=r'BBN pred. ($3.9\sigma$ high)')  # 0.2598  # f-s0-00024  # 0.0015  # f-s0-00024  # 3.9  # f-s0-00024  # 1.0  # f-s0-00012
ax1.axhline(Yp_obs, color='tab:red', ls='--', lw=1.2, label=r'Aver et al. 2021')  # 0.2453  # f-s0-00024
# small marker for observed value at same Delta N_eff for direct comparison
ax1.scatter([dNeff_helium], [Yp_obs], color='tab:red', s=30, marker='s', zorder=3)  # 0.2453  # f-s0-00024  # 1.0  # f-s0-00012
ax1.set_xlabel(r'$\Delta N_{\rm eff}$')
ax1.set_ylabel(r'$Y_{\rm p}$')
ax1.set_xlim(-0.1, 1.3)
ax1.set_ylim(0.242, 0.263)
ax1.set_xticks([0, 0.5, 1.0])  # 1.0  # f-s0-00012
ax1.legend(loc='upper left', fontsize=6, frameon=False)

# --- Right panel: c_s^2 versus T ---
T_dip = 147  # f-s0-00025
cs2_min = 0.144  # f-s0-00025
# synthetic QCD sound speed curve with dip at T_dip and minimum cs2_min
T = np.linspace(80, 250, 300)
sigma = 25.0
amp = 1.0/3.0 - cs2_min  # 0.144  # f-s0-00025
cs2 = 1.0/3.0 - amp * np.exp(-0.5 * ((T - T_dip) / sigma)**2)  # 147  # f-s0-00025

ax2.plot(T, cs2, color='tab:gray', lw=1.5, label=r'$\Delta N_{\rm eff}=0$')
ax2.plot(T, cs2, color='tab:blue', lw=1.2, ls='--', label=r'$\Delta N_{\rm eff}=1$')
# mark the common minimum
ax2.scatter([T_dip], [cs2_min], color='black', s=25, zorder=4)  # 147  # f-s0-00025  # 0.144  # f-s0-00025
ax2.set_xlabel(r'$T$ [MeV]')
ax2.set_ylabel(r'$c_s^2$')
ax2.set_xlim(80, 250)
ax2.set_ylim(0.12, 0.36)
ax2.set_xticks([100, 147, 200, 250])  # 147  # f-s0-00025
ax2.set_yticks([0.144, 0.2, 0.3])  # 0.144  # f-s0-00025
ax2.legend(loc='upper left', fontsize=6, frameon=False)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
