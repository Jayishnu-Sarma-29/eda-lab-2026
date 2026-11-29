from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "E9 Bulk Terminal Breakdown Data.csv"
df = pd.read_csv(csv_path)

VDS = df["drain OuterVoltage"]
ID = df["drain TotalCurrent"].abs()

ID_breakdown = 1e-6


# Find the two points surrounding ID = 1e-6
for i in range(len(ID) - 1):

    if (ID.iloc[i] < ID_breakdown and ID.iloc[i + 1] >= ID_breakdown):

        V1 = VDS.iloc[i]
        V2 = VDS.iloc[i + 1]

        I1 = ID.iloc[i]
        I2 = ID.iloc[i + 1]

        # Linear interpolation
        V_breakdown = V1 + ((ID_breakdown - I1) / (I2 - I1)) * (V2 - V1)

        break


plt.figure(figsize=(10,5))

plt.plot(VDS, ID*(10**6), linewidth=2, label="$I_D$-$V_{DS}$")

plt.scatter(V_breakdown, ID_breakdown*(10**6), s=50)

plt.annotate(
    "Breakdown\n"
    f"$V_{{BR}}$={V_breakdown:.4f} V, "
    f"$I_{{BR}}$=1 µA",
    xy=(V_breakdown, ID_breakdown*(10**6)),
    xytext=(V_breakdown - 0.07, ID_breakdown*(10**6) + 10),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel(r"$V_{DS}$ (V)")
plt.ylabel(r"$I_D$ (µA)")
plt.title("E9 Bulk Terminal Breakdown Characteristic")
plt.grid(True, alpha=0.75)
plt.legend()
plt.tight_layout()

plt.savefig(folder / "E9_Breakdown.png", dpi=1000, bbox_inches="tight")
plt.savefig(folder / "E9_Breakdown.pdf", bbox_inches="tight")

plt.show()