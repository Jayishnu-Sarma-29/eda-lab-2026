import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

file_path=r'/home/jayishnusarma/25EC01008/LAB 2/Sample/MOSFET_ID_VGS.csv'
dft = pd.read_csv(file_path) # columns: V_DS (V), V_GS (V), I_D (mA)

fig, ax = plt.subplots(1, 2, figsize=(11, 4.2)) # two panels side by side
for v_ds, g in dft.groupby('V_DS (V)'):
    g = g.sort_values('V_GS (V)') # ALWAYS sort the sweep axis
    gm = np.gradient(g['I_D (mA)'], g['V_GS (V)'])
    ax[0].plot(g['V_GS (V)'], g['I_D (mA)'], linewidth=2, label=f'$V_{{DS}}$ = {v_ds} V')
    ax[1].plot(g['V_GS (V)'], gm, linewidth=2, label=f'$V_{{DS}}$ = {v_ds} V')

peak_index = np.argmax(gm)
peak_gm = gm[peak_index]
peak_vgs = g['V_GS (V)'].iloc[peak_index]
ax[1].plot(peak_vgs, peak_gm, 'ro', markersize=8)
ax[1].annotate(
    f'$g_{{m,max}}$ = {peak_gm:.3f} mS',
    xy=(peak_vgs, peak_gm),
    xytext=(-100, -100),
    textcoords='offset points',
    arrowprops=dict(arrowstyle='->')
)
print(f'Peak gm={peak_gm:.3f} mS at Vgs={peak_vgs} V')

ax[0].set_title('Transfer characteristics', fontweight='bold')
ax[0].set_xlabel('$V_{GS}$ (V)'); ax[0].set_ylabel('$I_D$ (mA)')
ax[1].set_title('Transconductance $g_m = dI_D/dV_{GS}$', fontweight='bold')
ax[1].set_xlabel('$V_{GS}$ (V)'); ax[1].set_ylabel('$g_m$ (mS)')
for a in ax:
    a.grid(True, linestyle='--', alpha=0.6)
    a.legend(fontsize=9)
plt.tight_layout()
plt.savefig('E9_gm_transfer.png', dpi=350) # save BEFORE show
plt.show()