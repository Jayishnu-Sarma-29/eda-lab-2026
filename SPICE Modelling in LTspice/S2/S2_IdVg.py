from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
data_path = folder / "S2_IdVg.txt"
plot_path = folder / "S2_IdVg.png"

df = pd.read_csv(data_path, sep=r"\s+")

vg = df["Vg"].to_numpy()
id_vds_005 = df["Id(M1)"].to_numpy()
id_vds_11 = df["Id(M2)"].to_numpy()

vds_values = [0.05, 1.1]
currents = [id_vds_005, id_vds_11]
labels = [r"$V_{DS}=0.05$ V", r"$V_{DS}=1.1$ V"]

fig, axes = plt.subplots(1, 2, figsize=(13, 4))

for ax in axes:
    ax.plot(vg, id_vds_005 * 1e6, label=labels[0], linewidth=2)
    ax.plot(vg, id_vds_11 * 1e6, label=labels[1], linewidth=2)
    ax.set_xlabel(r"Gate Voltage, $V_{GS}$ (V)")
    ax.set_ylabel(r"Drain Current, $I_D$ ($\mu$A)")
    ax.grid(True, which="both", linestyle="--", alpha=0.5)
    ax.legend()

axes[0].set_title(r"$I_D$–$V_{GS}$ Transfer Characteristic (Linear Scale)")
axes[1].set_title(r"$I_D$–$V_{GS}$ Transfer Characteristic (Log Scale)")
axes[1].set_yscale("log")
axes[1].set_ylim(bottom=1e-3)

fig.suptitle("S2: 65 nm NMOS Transfer Characteristics", fontsize=14)
fig.tight_layout()
fig.savefig(plot_path, dpi=1000, bbox_inches="tight")
plt.show()

width = 1e-6
length = 65e-9
threshold_current = 100e-9 * width / length

def interpolate_vth(vg_values, id_values, target_current):
    return np.interp(target_current, id_values, vg_values)

def extract_vth_lin(vg_values, id_values):
    gm = np.gradient(id_values, vg_values)
    i = int(np.argmax(gm))
    return vg_values[i] - id_values[i] / gm[i]

def calculate_ss(vg_values, id_values):
    valid = (id_values > 0) & (id_values < 1e-6)
    slope = np.gradient(
        np.log10(id_values[valid]),
        vg_values[valid]
    )
    slope = slope[np.isfinite(slope) & (slope > 0)]
    return 1000 / np.max(slope)

vth_lin = [
    extract_vth_lin(vg, ids)
    for ids in currents
]

vth_cc = [
    interpolate_vth(vg, ids, threshold_current)
    for ids in currents
]

dibl = (vth_cc[0] - vth_cc[1]) / (vds_values[1] - vds_values[0]) * 1000

ss_values = [
    calculate_ss(vg, ids)
    for ids in currents
]

ion_values = [
    np.interp(1.1, vg, ids) * 1e3
    for ids in currents
]

ioff_values = [
    np.interp(0.0, vg, ids) * 1e9
    for ids in currents
]

print("\nS2: Transfer Characteristic Summary")
print(f"Constant-current threshold reference: {threshold_current * 1e6:.3f} µA")
print("Vth,lin: x-intercept of tangent at maximum gm.")
print("Vth,cc: Vgs at Id = 100 nA x W/L.")
print("DIBL: (Vth,cc at 0.05 V - Vth,cc at 1.1 V) / 1.05.")
print("SS: subthreshold swing in mV/dec.")
print("Ion: Id at Vgs = 1.1 V, Vds = 1.1 V.")
print("Ioff: Id at Vgs = 0 V, Vds = 1.1 V.\n")

print(
    f"{'Vds (V)':>9} {'Vth,lin (V)':>13} "
    f"{'Vth,cc (V)':>12} {'DIBL (mV/V)':>14} "
    f"{'SS (mV/dec)':>14} {'Ion (mA/um)':>14} "
    f"{'Ioff (nA/um)':>15}"
)
print("-" * 97)

for i, vds in enumerate(vds_values):
    print(
        f"{vds:9.2f} {vth_lin[i]:13.4f} "
        f"{vth_cc[i]:12.4f} {dibl:14.3f} "
        f"{ss_values[i]:14.3f} {ion_values[i]:14.3f} "
        f"{ioff_values[i]:15.3f}"
    )

print(f"\nPlot saved at 1000 dpi: {plot_path}")