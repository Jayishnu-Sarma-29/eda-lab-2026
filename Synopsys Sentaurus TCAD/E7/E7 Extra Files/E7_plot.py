from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent

default_csv = folder / "E7_Default.csv"
no_hfs_csv = folder / "E7_Without_HighFieldSaturation.csv"

df_default = pd.read_csv(default_csv)
df_no_hfs = pd.read_csv(no_hfs_csv)

VGS_default = df_default["gate OuterVoltage"]
ID_default = df_default["drain TotalCurrent"]

VGS_no_hfs = df_no_hfs["gate OuterVoltage"]
ID_no_hfs = df_no_hfs["drain TotalCurrent"]

plt.figure(figsize=(10, 5))

plt.plot(VGS_default, ID_default, linewidth=2, label="Default")

plt.plot(VGS_no_hfs, ID_no_hfs, linewidth=2, label="Without HighFieldSaturation")

plt.xlabel(r"$V_{GS}$ (V)")
plt.ylabel(r"$I_D$ (A)")
plt.title("E7 $I_D$-$V_{GS}$ Characteristics - Physics Check")
plt.grid(True, alpha=0.5)
plt.legend()
plt.tight_layout()

plt.savefig(folder / "E7_Physics_Check.png", dpi=1000, bbox_inches="tight")
plt.savefig(folder / "E7_Physics_Check.pdf", bbox_inches="tight")

plt.show()