import numpy as np
import matplotlib.pyplot as plt

vd = np.arange(0, 0.81, 0.01)

VT = 0.02585
IS = 1e-12
n_values = [1,1.5,2]

# fig, ax = plt.subplots(1,3,figsize=(12,4))

for index in range(0,3):
    n = n_values[index]
    id = IS * (np.exp(vd/(n*VT)) - 1)
    gd = np.gradient(id, vd)
    # print(f'n={n}')
    # print(id)
    # ax[index].plot(vd, id * 10**(3*index), linewidth=2, label=f'$n$ = {n}')
    plt.semilogy(vd, id, linewidth=2, label=f'$n$ = {n}')
    # plt.semilogy(vd, gd, linewidth=2, label=f'$n$ = {n}')

# plt.yscale('log')
# plt.suptitle('Shockley Diode I-V Characteristics', fontsize=14, fontweight='bold')
plt.title('Shockley Diode I-V Characteristics', fontsize=14, fontweight='bold')
# plt.title('Shockley Diode g-V Characteristics', fontsize=14, fontweight='bold')
# # case={0:'A', 1:'mA', 2:r'$\mu$A'}
# for i in range (0,3):
#     ax[i].set_xlabel('Diode Voltage, $V_D$ (V)', fontsize=12)
#     ax[i].set_ylabel(f"Diode Current, $I_D$ ({case[i]})", fontsize=12)
#     ax[i].legend(title='Ideality Factor')
#     ax[i].grid(True, which='both', linestyle='--', alpha=0.6)


plt.xlabel('Diode Voltage, $V_D$ (V)', fontsize=12)
plt.ylabel('Diode Current, $I_D$ (A)', fontsize=12)
# plt.ylabel('Small-Signal Diode Conductance, $g_d$ (S)', fontsize=12)

plt.legend(title='Ideality Factor')
plt.grid(True, which='both', linestyle='--', alpha=0.6)
plt.tight_layout()

# plt.savefig('diode_gv.png', dpi=350)
# plt.savefig('diode_iv.png', dpi=350)
plt.savefig('diode_ivlog.png', dpi=350)
plt.show()
