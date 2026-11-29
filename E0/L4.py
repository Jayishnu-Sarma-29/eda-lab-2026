
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "25EC01008_INV_VTCnew.txt"

df = pd.read_csv(csv_path, sep='\t')

Vin = df["Vin"]
Vout = df["V(vout)"]

Vm = 2.24490003783


plt.figure(figsize=(7, 5))
plt.plot(Vin, Vout, label="CMOS Inverter")
plt.scatter(Vm, 2.5, color="red", zorder=3)

plt.annotate(
    f"$V_m$ = {Vm:.3f} V",
    xy=(Vm, 2.5),
    xytext=(2.9, 3.5),
    bbox=dict(boxstyle="round", facecolor="white", edgecolor="red"),
    arrowprops=dict(arrowstyle="->", color="red")
)

plt.xlabel("$V_{IN}$ (V)")
plt.ylabel("$V_{OUT}$ (V)")
plt.title("Voltage Transfer Characteristic")
plt.xlim(0, 5)
plt.ylim(0, 5)
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig(folder / "25EC01008_INV_L4.png", dpi=300)
plt.show()