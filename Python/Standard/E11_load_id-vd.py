import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

file_path = r'/home/jayishnusarma/25EC01008/LAB 2/Sample/Diode_IV_Temperature.csv'

try:
    df = pd.read_csv(file_path)
    print("CSV file successfully loaded!")
    print(df.columns)  # ALWAYS check the exact column names
except FileNotFoundError:
    print(f"Error: Could not find '{file_path}'. Check the path and try again.")
    exit()

plt.figure(1, figsize=(10, 6))
for temperature, group in df.groupby('T (C)'):
    group = group.sort_values('V (V)')
    plt.plot(
        group['V (V)'],
        group['I (mA)'],
        marker='o',
        linewidth=2,
        label=f'T = {temperature} °C'
    )

plt.title('Diode I-V Characteristics at Different Temperatures', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Diode Voltage, $V_D$ (V)', fontsize=12, labelpad=10)
plt.ylabel('Diode Current, $I_D$ (mA)', fontsize=12, labelpad=10)
plt.legend(title='Ambient Temperature', title_fontsize='11', loc='best', fontsize='10')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.savefig('diode_iv_temperature.png', dpi=2000)
plt.show()