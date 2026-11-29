from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
idvd_path = folder / "S5_7_IdVd.txt"
idvg_path = folder / "S5_7_IdVg.txt"
plot_path = folder / "S5_7.png"

idvd = pd.read_csv(idvd_path, sep=r"\s+")
idvg = pd.read_csv(idvg_path, sep=r"\s+")

vd = idvd["Vd"].to_numpy()
idvd_values = [idvd["Id(M1)"].to_numpy(), idvd["Id(M2)"].to_numpy(), idvd["Id(M3)"].to_numpy()]

vg = idvg["Vg"].to_numpy()
idvg_values = [idvg["Id(M1)"].to_numpy(), idvg["Id(M2)"].to_numpy(), idvg["Id(M3)"].to_numpy()]

labels = [r"$W_{\mathrm{int}}=0$ nm", r"$W_{\mathrm{int}}=5$ nm", r"$W_{\mathrm{int}}=40$ nm"]
wint_values = [0, 5, 40]
effective_widths = [1 - 2 * value / 1000 for value in wint_values]

fig, axes = plt.subplots(1, 2, figsize=(13, 4))

for current, label in zip(idvg_values, labels):
    axes[0].plot(vg, current * 1e3, label=label, linewidth=2)

axes[0].set_title(r"$I_D$-$V_G$ Transfer Characteristics ($V_D=0.4$ V)")
axes[0].set_xlabel(r"Gate Voltage, $V_G$ (V)")
axes[0].set_ylabel(r"Drain Current, $I_D$ (mA)")
axes[0].grid(True, linestyle="--", alpha=0.5)
axes[0].legend()

for current, label in zip(idvd_values, labels):
    axes[1].plot(vd, current * 1e3, label=label, linewidth=2)

axes[1].set_title(r"$I_D$-$V_D$ Output Characteristics ($V_G=1.1$ V)")
axes[1].set_xlabel(r"Drain Voltage, $V_D$ (V)")
axes[1].set_ylabel(r"Drain Current, $I_D$ (mA)")
axes[1].grid(True, linestyle="--", alpha=0.5)
axes[1].legend()

fig.suptitle(r"S5.7: NMOS Characteristics for Different $W_{\mathrm{int}}$ Values", fontsize=14)
fig.tight_layout()
fig.savefig(plot_path, dpi=1000, bbox_inches="tight")
plt.show()

rows = []

for model, wint_nm, effective_width, current in zip(["M1", "M2", "M3"], wint_values, effective_widths, idvg_values):
    target_current = 100e-9 * (effective_width / (65 / 1000))
    positive = current > 0
    vg_pos = vg[positive]
    id_pos = current[positive]

    gm = np.gradient(id_pos, vg_pos)
    gm_index = np.argmax(gm)
    slope = gm[gm_index]
    vth_lin = vg_pos[gm_index] - id_pos[gm_index] / slope if slope != 0 else np.nan

    crossing = np.where((id_pos[:-1] - target_current) * (id_pos[1:] - target_current) <= 0)[0]
    if len(crossing):
        i = crossing[0]
        vth_cc = np.interp(target_current, id_pos[i:i + 2], vg_pos[i:i + 2])
    else:
        vth_cc = np.nan

    log_id = np.log10(id_pos)
    dlog_id = np.gradient(log_id, vg_pos)
    valid = np.isfinite(dlog_id) & (dlog_id > 0)
    ss = 1000 / np.max(dlog_id[valid]) if np.any(valid) else np.nan

    ion = np.interp(1.1, vg, current) * 1e3
    ioff = np.interp(0.0, vg, current) * 1e9

    rows.append([model, wint_nm, vth_lin, vth_cc, ss, ion, ioff])

table = pd.DataFrame(
    rows,
    columns=[
        "Model", "Wint (nm)", "Vth,lin (V)", "Vth,cc (V)",
        "SS (mV/dec)", "Ion (mA)", "Ioff (nA)"
    ]
)

print("\nS5.7 Parameter Summary")
print("\nS5.7: Parameter Summary")
print("=" * 100)
print(table.to_string(
    index=False,
    formatters={
        "Wint (nm)": "{:.1f}".format,
        "Vth,lin (V)": "{:.4f}".format,
        "Vth,cc (V)": "{:.4f}".format,
        "SS (mV/dec)": "{:.2f}".format,
        "Ion (mA)": "{:.6f}".format,
        "Ioff (nA)": "{:.3f}".format
    },
    justify="center",
    col_space=14
))
print("=" * 100)
print(f"\nPlot saved at 1000 dpi: {plot_path}")
