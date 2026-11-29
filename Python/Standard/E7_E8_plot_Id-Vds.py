import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

file_path=r'/home/jayishnusarma/25EC01008/LAB 2/Sample/MOSFET_ID_VDS.csv'
try:
    df = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(df.columns) # ALWAYS check the exact column names
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()

plt.figure(1, figsize=(10, 6))
for v_gs, group in df.groupby('V_GS (V)'):
    plt.plot(
        group['V_DS (V)'], # x data
        group['I_D (mA)'], # y data
        marker='o', # a dot at every measured point
        linewidth=2, # thicker line
        label=f'$V_{{GS}}$ = {v_gs} V' # legend entry; {{ }} escapes a brace
    )

plt.title('MOSFET Output Characteristics ($I_D$ vs $V_{DS}$)',
        fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Drain Current, $I_D$ (mA)', fontsize=12, labelpad=10)
plt.legend(title='Gate-Source Voltage', title_fontsize='11', loc='upper left', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout() # stop labels being clipped
plt.savefig('id_vds.png', dpi=300) # save BEFORE plt.show()
#
# 5. A second, separate window for the derivative
# np.gradient(y, x) returns dy/dx with the same length as y.
# Units here: mA / V = mS.
#
plt.figure(2,figsize=(10,6))
for v_gs, group in df.groupby('V_GS (V)'):
    vds=group['V_DS (V)']
    id=group['I_D (mA)']
    did_dvds=np.gradient(id, vds)    
    plt.plot(
        vds,did_dvds,
        marker='s', # a dot at every measured point
        linestyle='--', 
        linewidth=2, # thicker line
        label=f'$V_{{GS}}$ = {v_gs} V' # legend entry; {{ }} escapes a brace
    )

plt.title('MOSFET Differential Output Conductance ($g_d = dI_D/dV_{DS}$)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Drain-to-Source Voltage, $V_{DS}$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Conductance, $g_d$ (mS or mA/V)', fontsize=12, labelpad=10)
plt.legend(title='Gate-Source Voltage', loc='upper right', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()

# Highest VGS group is the last group processed
v_ds_sat = vds.iloc[-1]
gd_sat = did_dvds[-1]
# r0 = 1/gd
r0 = 1 / gd_sat
print(f'r_0 = {r0:.3f} kΩ')

# Mark the saturation point
plt.plot(v_ds_sat, gd_sat, 'ro', markersize=8)
plt.annotate(f'$r_0$ = {r0:.3f} kΩ', xy=(v_ds_sat, gd_sat), xytext=(-50, 30), textcoords='offset points', arrowprops=dict(arrowstyle='->'))
plt.savefig('E7_E8_gd_vds.png', dpi=300)
plt.show()