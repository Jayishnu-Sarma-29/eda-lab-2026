import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

file_path = r'/home/jayishnusarma/25EC01008/LAB 2/Sample/MOSFET_ID_VGS.csv'

try:
    dft = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(dft.columns)  # ALWAYS check the exact column names
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()


plt.figure(1, figsize=(10, 6))
VT_values = []
for v_ds, group in dft.groupby('V_DS (V)'):
    group = group.sort_values('V_GS (V)')

    vgs = group['V_GS (V)']
    id = group['I_D (mA)']

    linear = (vgs >= 3.5) & (vgs <= 5.0)
    x = vgs[linear]
    y = id[linear]

    m, c = np.polyfit(x, y, 1)

    VT = -c / m
    VT_values.append((v_ds, VT))

    print(f'VDS = {v_ds:.3f} V')
    print(f'VT  = {VT:.3f} V')
    print()

    plt.plot(vgs, id, marker='o', linewidth=2, label=f'$V_{{DS}}$ = {v_ds} V')

    vgs_fit = np.linspace(VT, vgs.max(), 100)
    id_fit = m * vgs_fit + c

    plt.plot(vgs_fit, id_fit, linestyle='--', linewidth=1)

    # Mark VT
    plt.plot(VT, 0, 'ro', markersize=4)

VT_text = '\n'.join(
    [f'$V_{{DS}}$ = {vds:.2f} V  →  $V_T$ = {vt:.3f} V' for vds, vt in VT_values]
)

plt.text(
    0.02,
    0.97,
    VT_text,
    transform=plt.gca().transAxes,
    verticalalignment='top',
    fontsize=10,
    bbox=dict(boxstyle='round', alpha=0.8)
)

plt.title('Threshold Voltage Extraction', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('$V_{GS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('$I_{D}$ (mA)', fontsize=12, labelpad=10)
plt.legend(title='$V_{DS}$', title_fontsize='11', loc='best', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('threshold_extraction.png', dpi=350)
plt.show()