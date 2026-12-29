import matplotlib.pyplot as plt
import numpy as np

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.5, 4), sharex=True)

# left panel: theta_D/theta_* vs Delta N_eff
x_r_fixed_H0 = np.array([
    -1.0,  # f-s0-00015
    -0.5,  # f-s0-00008
    0.0,  # f-s0-00008
    0.5,  # f-s0-00008
    1.0,  # f-s0-00015
])
y_r_fixed_H0 = np.array([
    0.150498,  # f-s0-00015
    0.152511,  # f-s0-00008
    0.154429,  # f-s0-00008
    0.156263,  # f-s0-00008
    0.158021,  # f-s0-00015
])

x_r_fixed_th = np.array([
    -0.5,  # f-s0-00247
    0.0,  # f-s0-00247
    0.956,  # f-s0-00247
])
y_r_fixed_th = np.array([
    0.1525108,  # f-s0-00247
    0.1544290,  # f-s0-00247
    0.1578686,  # f-s0-00247
])

ax1.plot(x_r_fixed_H0, y_r_fixed_H0, marker='o', color='C0', label=r'fixed $H_0$')
ax1.plot(x_r_fixed_th, y_r_fixed_th, marker='s', color='C1', label=r'fixed $100\theta_*$')

ax1.set_xlabel(r'$\Delta N_{\rm eff}$')
ax1.set_ylabel(r'$\theta_D/\theta_*$')
ax1.set_xticks([-1, -0.5, 0, 0.5, 1])
ax1.grid(alpha=0.3)
ax1.legend(frameon=False, loc='upper left')

# right panel: 100 theta_D vs Delta N_eff
x_D_fixed_H0 = np.array([
    0.0,  # f-s0-00286
    1.0,  # f-s0-00286
])
y_D_fixed_H0 = np.array([
    0.160788,  # f-s0-00286
    0.159245,  # f-s0-00286
])

x_D_fixed_th = np.array([
    0.0,  # f-s0-00017
    1.0,  # f-s0-00017
])
y_D_fixed_th = np.array([
    0.160788,  # f-s0-00017
    0.164515,  # f-s0-00017
])

ax2.plot(x_D_fixed_H0, y_D_fixed_H0, marker='o', color='C0', label=r'fixed $H_0$')
ax2.plot(x_D_fixed_th, y_D_fixed_th, marker='s', color='C1', label=r'fixed $100\theta_*$')

ax2.set_xlabel(r'$\Delta N_{\rm eff}$')
ax2.set_ylabel(r'$100\,\theta_D$')
ax2.set_xticks([-1, -0.5, 0, 0.5, 1])
ax2.grid(alpha=0.3)
ax2.legend(frameon=False, loc='upper left')

plt.tight_layout()
plt.savefig('figure.pdf', bbox_inches='tight')
