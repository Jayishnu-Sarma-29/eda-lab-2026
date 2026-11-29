from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
data_path = folder / "S7_CMOS_Inverter.txt"
plot_path = folder / "S7_CMOS_Inverter.png"

df = pd.read_csv(data_path, sep=r"\s+")

vin = df["Vin"].to_numpy()
vout = df["V(vout)"].to_numpy()

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(vin, vout, linewidth=2, label="CMOS inverter")
ax.set_title(r"S7: CMOS Inverter Voltage Transfer Characteristic ($V_{DD}=1.1\,\mathrm{V}$)")
ax.set_xlabel(r"Input Voltage, $V_{\mathrm{in}}$ (V)")
ax.set_ylabel(r"Output Voltage, $V_{\mathrm{out}}$ (V)")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(plot_path, dpi=1000, bbox_inches="tight")
plt.show()

print(f"\nPlot saved at 1000 dpi: {plot_path}")