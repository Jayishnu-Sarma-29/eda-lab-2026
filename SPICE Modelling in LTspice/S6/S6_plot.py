from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
idvd_path = folder / "S6_IdVd.txt"
idvg_path = folder / "S6_IdVg.txt"
plot_path = folder / "S6.png"

idvd = pd.read_csv(idvd_path, sep=r"\s+")
idvg = pd.read_csv(idvg_path, sep=r"\s+")

vd = idvd["Vd"].to_numpy()
idvd_tcad = idvd["I(I1)"].to_numpy()
idvd_spice = idvd["Id(M1)"].to_numpy()

vg = idvg["Vg"].to_numpy()
idvg_tcad = idvg["I(I2)"].to_numpy()
idvg_spice = idvg["Id(M2)"].to_numpy()

fig, axes = plt.subplots(1, 2, figsize=(13, 4))

axes[0].plot(vg, idvg_tcad * 1e3, label="TCAD", linewidth=2)
axes[0].plot(vg, idvg_spice * 1e3, label="LTspice", linewidth=2)
axes[0].set_title(r"$I_D$-$V_G$ Transfer Characteristics ($V_D=0.4$ V)")
axes[0].set_xlabel(r"Gate Voltage, $V_G$ (V)")
axes[0].set_ylabel(r"Drain Current, $I_D$ (mA)")
axes[0].grid(True, linestyle="--", alpha=0.5)
axes[0].legend()

axes[1].plot(vd, idvd_tcad * 1e3, label="TCAD", linewidth=2)
axes[1].plot(vd, idvd_spice * 1e3, label="LTspice", linewidth=2)
axes[1].set_title(r"$I_D$-$V_D$ Output Characteristics ($V_G=0.9$ V)")
axes[1].set_xlabel(r"Drain Voltage, $V_D$ (V)")
axes[1].set_ylabel(r"Drain Current, $I_D$ (mA)")
axes[1].grid(True, linestyle="--", alpha=0.5)
axes[1].legend()

fig.suptitle("S6: TCAD and LTspice Comparison", fontsize=14)
fig.tight_layout()
fig.savefig(plot_path, dpi=1000, bbox_inches="tight")
plt.show()

print(f"\nPlot saved at 1000 dpi: {plot_path}")
