import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).resolve().parent

file_no_ref = folder / "n10_des_no_refinement.csv"
file_1nm = folder / "n13_des_1nm.csv"

df_no_ref = pd.read_csv(file_no_ref)
df_1nm = pd.read_csv(file_1nm)

VGS_no_ref = df_no_ref["gate OuterVoltage"]
ID_no_ref = df_no_ref["drain TotalCurrent"]*(10**3)

VGS_1nm = df_1nm["gate OuterVoltage"]
ID_1nm = df_1nm["drain TotalCurrent"]*(10**3)

ID_no_ref_3V = ID_no_ref[VGS_no_ref == 3.0].iloc[0]
ID_1nm_3V = ID_1nm[VGS_1nm == 3.0].iloc[0]
print(ID_1nm_3V, ID_no_ref_3V)

plt.figure(figsize=(10, 5))

plt.plot(VGS_no_ref, ID_no_ref, linewidth=2, label="No interface refinement")

plt.scatter([3.0], [ID_no_ref_3V], s=50,)

plt.plot(VGS_1nm, ID_1nm, linewidth=2, label="1 nm interface refinement")

plt.scatter([3.0], [ID_1nm_3V], s=55)

plt.annotate(
    f"No refinement\n$I_D$={ID_no_ref_3V:.3f} mA",
    xy=(3.0, ID_no_ref_3V),
    xytext=(2.4, ID_no_ref_3V + 0.075),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.annotate(
    f"1 nm refinement\n$I_D$={ID_1nm_3V:.3f} mA",
    xy=(3.0, ID_1nm_3V),
    xytext=(3.1, ID_1nm_3V - 0.17),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel(r"$V_{GS}$ (V)")
plt.ylabel(r"$I_D$ (mA)")
plt.title(r"E4 $I_D$-$V_{GS}$ Characteristics - Interface Mesh Refinement")
plt.grid(True, alpha=0.5)
plt.legend()
plt.tight_layout()

plt.savefig(folder/"E4_NoRef_vs_1nm.png", dpi=1000, bbox_inches="tight")
plt.savefig(folder/"E4_NoRef_vs_1nm.pdf", bbox_inches="tight")

plt.show()