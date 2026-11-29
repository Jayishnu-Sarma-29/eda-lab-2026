from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
data_path = folder / "S4_IdVg.txt"
plot_path = folder / "S4_IdVg.png"
pdf_path = folder / "S4_IdVg.pdf"

df = pd.read_csv(data_path, sep=r"\s+")

vg = df["Vg"].to_numpy()

curves = {
    r"$U_A=U_B=0$": df["Id(M1)"].to_numpy(),
    "Default model": df["Id(M2)"].to_numpy(),
    r"$V_{SAT}=100\times$default": df["Id(M3)"].to_numpy(),
}

fig, ax = plt.subplots(figsize=(10, 5))

for label, idrain in curves.items():
    ax.plot(vg, idrain * 1e6, linewidth=2, label=label)

ax.set_xlabel(r"Gate Voltage, $V_{GS}$ (V)")
ax.set_ylabel(r"Drain Current, $I_D$ ($\mu$A)")
ax.set_title(r"S4: $I_D$–$V_{GS}$ Transfer Characteristics at $V_{DS}=1.1$ V")
ax.grid(True, which="both", linestyle="--", alpha=0.5)
ax.legend()

fig.tight_layout()
fig.savefig(plot_path, dpi=1000, bbox_inches="tight")
fig.savefig(pdf_path, bbox_inches="tight")
plt.show()

width = 1e-6
length = 65e-9
threshold_current = 100e-9 * width / length

def extract_vth_lin(vg_values, id_values):
    gm = np.gradient(id_values, vg_values)
    i = np.argmax(gm)
    return vg_values[i] - id_values[i] / gm[i]

def extract_vth_cc(vg_values, id_values, target_current):
    return np.interp(target_current, id_values, vg_values)

def extract_ss(vg_values, id_values):
    valid = (id_values > 0) & (id_values < 1e-6)
    log_id = np.log10(id_values[valid])
    vg_sub = vg_values[valid]
    slope = np.gradient(log_id, vg_sub)
    return 1000 / np.max(slope)

print("\nS4: Transfer Characteristic Summary at Vds = 1.1 V")
print(f"Vth,cc reference current: {threshold_current * 1e6:.3f} µA")
print("Vth,lin: x-intercept of the tangent at maximum gm.")
print("Vth,cc: Vgs at Id = 100 nA x W/L.")
print("SS: steepest subthreshold slope in mV/dec.")
print("Ion: Id at Vgs = 1.1 V.")
print("Ioff: Id at Vgs = 0 V.\n")

print(
    f"{'Model':<28} {'Vth,lin (V)':>12} "
    f"{'Vth,cc (V)':>12} {'SS (mV/dec)':>14} "
    f"{'Ion (mA/um)':>14} {'Ioff (nA/um)':>15}"
)
print("-" * 99)

for label, idrain in curves.items():
    vth_lin = extract_vth_lin(vg, idrain)
    vth_cc = extract_vth_cc(vg, idrain, threshold_current)
    ss = extract_ss(vg, idrain)
    ion = np.interp(1.1, vg, idrain) * 1e3
    ioff = np.interp(0.0, vg, idrain) * 1e9

    print(
        f"{label:<28} {vth_lin:12.4f} "
        f"{vth_cc:12.4f} {ss:14.3f} "
        f"{ion:14.3f} {ioff:15.3f}"
    )

print(f"\nSaved PNG: {plot_path}")
print(f"Saved PDF: {pdf_path}")