import matplotlib.pyplot as plt
import numpy as np

fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(6.5, 4), gridspec_kw={'width_ratios': [1.6, 1]})

# --- Panel A: Dodelson-Widrow plane m_s vs sin^2 2theta ---
# Benchmark point (BBN-allowed, under closure)
m_bench = 7100  # f-s0-00019  # 7.1 keV in eV
sin_bench = 7e-11  # f-s0-00019
omega_bench = 0.033  # f-s0-00019
omega_lim = 0.12  # f-s0-00049

# BBN 95% bound from 100 eV to 100 keV (Delta chi2 > 3.84)
m_bbn = np.array([100, 1e5])  # 100  # f-s0-00020  to 1e5  # f-s0-00020 eV
sin_bbn = np.array([2e-6, 7.61e-09])  # 2e-6  # f-s0-00020 , 7.61e-09  # f-s0-00020

# Overclosure contour Omega_s h^2 = 0.12 anchored to benchmark
# scaling Omega ~ m * sin^2 => sin^2_lim = sin_bench * (0.12/0.033) * (m_bench/m)
m_omega = np.logspace(np.log10(100), np.log10(1e6), 100)  # 100  # f-s0-00064 to 1e6  # f-s0-00064 eV
sin_omega = sin_bench * (omega_lim / omega_bench) * (m_bench / m_omega)

# Scan extents for context (not data, only ranges from findings)
# 100-pt scan: 1 keV to 1 MeV, 1e-13 to 3e-9  # f-s0-00049
# 200-pt scan: 100 eV to 1 MeV, 1e-12 to 1e-2  # f-s0-00064
# 3600-pt scan: 100 eV to 100 keV  # f-s0-00020

ax0.fill_between(m_omega, sin_omega, 1e-1, color='tab:orange', alpha=0.15, step='mid')
ax0.fill_between(m_bbn, sin_bbn, 1e-1, color='tab:red', alpha=0.12, step='mid')

ax0.loglog(m_omega, sin_omega, color='tab:orange', lw=1.8, ls='--', label=r'$\Omega_s h^2=0.12$')
ax0.loglog(m_bbn, sin_bbn, color='tab:red', lw=1.8, label=r'BBN 95% ($\Delta\chi^2>3.84$)')

ax0.scatter([m_bench], [sin_bench], marker='*', s=120, color='k', edgecolor='white', linewidth=0.5, zorder=5,
            label=r'3.5 keV bmk $7.1\,$keV, $7\times10^{-11}$')

ax0.set_xlim(80, 2e6)
ax0.set_ylim(5e-14, 2e-2)
ax0.set_xlabel(r"$m_s$ [eV]")
ax0.set_ylabel(r"$\sin^2 2\theta$")
ax0.set_xscale('log')
ax0.set_yscale('log')
ax0.legend(fontsize=6, loc='lower right', frameon=True, handlelength=1.5)

# --- Panel B: BBN vs overclosure fractions ---
# Counts from findings
bbn_3600 = 1120  # f-s0-00020
tot_3600 = 3600  # f-s0-00020
over_3600 = 1986  # f-s0-00020

bbn_100 = 2  # f-s0-00049
tot_100 = 100  # f-s0-00049
over_100 = 50  # f-s0-00049

bbn_200 = 98  # f-s0-00064
tot_200 = 200  # f-s0-00064
over_200 = 149  # f-s0-00064

# Fractions
bbn_frac = [bbn_3600/tot_3600, bbn_100/tot_100, bbn_200/tot_200]
over_frac = [over_3600/tot_3600, over_100/tot_100, over_200/tot_200]
# Delta N_eff threshold for BBN exclusion (smallest excluded)
dneff_min = 0.613  # f-s0-00064
# benchmark Delta N_eff and chi2 (allowed)
dneff_bench = 4.3e-04  # f-s0-00019
dchi2_bench = -0.006  # f-s0-00019
# 3.84 threshold is used in all BBN cuts
chi2_thr = 3.84  # f-s0-00049

x = np.arange(3)
w = 0.35
ax1.bar(x - w/2, bbn_frac, width=w, color='tab:red', alpha=0.85, label='BBN excluded')
ax1.bar(x + w/2, over_frac, width=w, color='tab:orange', alpha=0.85, label='Overclosure')

ax1.set_xticks(x)
ax1.set_xticklabels(['3600-pt\n100 eV-100 keV', '100-pt\n1 keV-1 MeV', '200-pt\n100 eV-1 MeV'], fontsize=6)
ax1.set_ylabel('Excluded fraction')
ax1.set_ylim(0, 1.05)
ax1.set_xlabel('Scan')
ax1.legend(fontsize=6, loc='upper right', frameon=True)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
