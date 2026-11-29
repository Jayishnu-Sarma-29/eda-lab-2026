import numpy as np
import matplotlib.pyplot as plt

# Physical constants
q = 1.602e-19
eps0 = 8.854e-12
eps_si = 11.7 * eps0
eps_ox = 3.9 * eps0

# Given MOSFET parameters
tox = 10e-9            # oxide thickness (m)
NA = 1e16 * 1e6        # cm^-3 -> m^-3
QF = 1e12 * q * 1e4    # cm^-2 -> C/m^2
W = 4e-6               # m
L = 0.18e-6            # m
mu_n = 400e-4          # cm^2/Vs -> m^2/Vs
phi_m = 4.1            # Aluminum metal work function (eV)

# Silicon parameters
chi_si = 4.05          # electron affinity (eV)
Eg = 1.12              # bandgap (eV)
ni = 1.5e10 * 1e6      # cm^-3 -> m^-3
Vt_thermal = 0.02585   # Thermal voltage at room temperature (V)
NC_over_NV = 2.6923    
lam = 0.1              # Channel-length modulation (1/V)

# Source-body voltage
VSB = 0.0              # V
# Required VGS values
VGS_values = [1, 2, 3]
# VDS sweep
VDS = np.linspace(0, 4, 401)

# MOSFET PARAMETERS
Cox = eps_ox / tox      # Oxide capacitance per unit area
phi_F = Vt_thermal * np.log(NA / ni)        # Fermi potential
phi_si = chi_si + Eg / 2 + 0.5 * Vt_thermal * np.log(NC_over_NV) + phi_F        # Silicon work function
phi_ms = phi_m - phi_si     # Metal-semiconductor work-function difference
VFB = phi_ms - QF / Cox     # Flat-band voltage
gamma = np.sqrt(2 * q * eps_si * NA) / Cox      # Body-effect coefficient
phi_t = 2 * phi_F + 6 * Vt_thermal      #Surface potential at threshold
VT = VFB + phi_t + gamma * np.sqrt(phi_t + VSB) + VSB       # Threshold voltage
beta = mu_n * Cox * W / L       # MOSFET beta
alpha = 1 + gamma / (2 * np.sqrt(phi_t + VSB))      # Level-3 alpha

# Print calculated parameters
print('MOSFET PARAMETERS')
print()
print(f'Cox      = {Cox:.4e} F/m^2')
print(f'phi_F    = {phi_F:.4f} V')
print(f'phi_ms   = {phi_ms:.4f} V')
print(f'VFB      = {VFB:.4f} V')
print(f'gamma    = {gamma:.4f} V^0.5')
print(f'VT       = {VT:.4f} V')
print(f'beta     = {beta:.4e} A/V^2')
print(f'alpha    = {alpha:.4f}')
print(f'lambda   = {lam:.3f} 1/V')
print()

# SPICE LEVEL 1
plt.figure(1, figsize=(10, 6))
for VGS in VGS_values:
    VOV = VGS - VT
    ID = np.zeros_like(VDS)
    if VOV > 0:
        # Boundary between linear and saturation regions
        VDS_sat = VOV
        linear = VDS <= VDS_sat
        saturation = VDS > VDS_sat
        # Linear region
        # ID = beta[(VGS-VT)VDS - VDS^2/2]
        ID[linear] = beta * (VOV * VDS[linear] - VDS[linear]**2 / 2)
        # Saturation region
        # ID = beta/2 (VGS-VT)^2 / (1-lam*(VDS-VOV))
        ID[saturation] = (0.5 * beta * VOV**2 / (1 - lam * (VDS[saturation]-VOV)))

    plt.plot(VDS, ID * 1e3, linewidth=2, label=f'$V_{{GS}}$ = {VGS} V')

plt.title('MOSFET $I_D$-$V_{DS}$ Characteristics - SPICE Level 1', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12)
plt.legend(title='$V_{GS}$', fontsize=10)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('E12_SPICE_Level1.png', dpi=350)

# SPICE LEVEL 3
plt.figure(2, figsize=(10, 6))
for VGS in VGS_values:
    VOV = VGS - VT
    ID = np.zeros_like(VDS)
    if VOV > 0:
        # Saturation occurs when:
        # VDS(sat) = (VGS - VT) / alpha
        VDS_sat = VOV / alpha
        linear = VDS <= VDS_sat
        saturation = VDS > VDS_sat
        # Level-3 linear region
        # ID = beta[(VGS-VT)VDS - alpha*VDS^2/2]
        ID[linear] = beta * (VOV * VDS[linear] - alpha * VDS[linear]**2 / 2)
        # Level-3 saturation region
        # ID = beta/(2*alpha) (VGS-VT)^2 / (1-lam*(VDS-VOV))
        ID[saturation] = ((0.5 * beta * VOV**2 / (1 - lam * (VDS[saturation]-(VOV/alpha)))))/alpha

    plt.plot(
        VDS,
        ID * 1e3,
        linewidth=2,
        label=f'$V_{{GS}}$ = {VGS} V'
    )

plt.title('MOSFET $I_D$-$V_{DS}$ Characteristics - SPICE Level 3', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12)
plt.legend(title='$V_{GS}$', fontsize=10)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('E12_SPICE_Level3.png', dpi=350)
plt.show()