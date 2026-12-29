import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(6.5, 4))

# median values from findings
z_erass = 0.288  # f-s0-00147
m_erass = 2.43  # f-s0-00147

z_psz2 = 0.224  # f-s0-00249
m_psz2 = 4.73  # f-s0-00249

z_act = 0.576  # f-s0-00129
m_act = 2.80  # f-s0-00129

z_sptsz = 0.55  # f-s0-00005
m_sptsz = 4.07  # f-s0-00005

z_sptecs = 0.49  # f-s0-00128
m_sptecs = 4.41  # f-s0-00128

ax.scatter(z_erass, m_erass, marker='o', s=70, label='eRASS1 cosmology', zorder=3)
ax.scatter(z_psz2, m_psz2, marker='s', s=70, label='Planck PSZ2', zorder=3)
ax.scatter(z_act, m_act, marker='^', s=70, label='ACT DR6', zorder=3)
ax.scatter(z_sptsz, m_sptsz, marker='D', s=70, label='SPT-SZ', zorder=3)
ax.scatter(z_sptecs, m_sptecs, marker='v', s=70, label='SPT-ECS', zorder=3)

ax.set_xlabel('Median redshift')
ax.set_ylabel(r'Median $M_{\rm 500c}$ [$10^{14} M_{\odot}$]')

ax.legend(loc='best', fontsize=8, frameon=True)

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
