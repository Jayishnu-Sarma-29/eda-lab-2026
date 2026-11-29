from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "E10_2_Qf_tox5_Breakdown.csv"
png_path = folder / "E10_2_Qf_tox5_Breakdown.png"
pdf_path = folder / "E10_2_Qf_tox5_Breakdown.pdf"

df = pd.read_csv(csv_path)

VDS = df["VDS_V"]
ID = df["ID_A"].abs()

ID_breakdown = 1e-6

for i in range(len(ID) - 1):

    if (ID.iloc[i] < ID_breakdown and ID.iloc[i + 1] >= ID_breakdown):

        V1 = VDS.iloc[i]
        V2 = VDS.iloc[i + 1]

        I1 = ID.iloc[i]
        I2 = ID.iloc[i + 1]

        V_breakdown = V1 + (
            (ID_breakdown - I1) / (I2 - I1)
        ) * (V2 - V1)

        break

print(f"Vbreakdown = {V_breakdown:.5f} V")

plt.figure(figsize=(10,5))

plt.plot(VDS, ID*(10**6), linewidth=2, label=r"$Q_f=1.242\times10^{10}$ cm$^{-2}$"
)

plt.scatter(V_breakdown, ID_breakdown*(10**6), s=50)

plt.annotate(
    "Breakdown\n"
    f"$V_{{BR}}={V_breakdown:.5f}$ V, "
    f"$I_{{BR}}=1$ µA",
    xy=(V_breakdown, ID_breakdown*(10**6)),
    xytext=(V_breakdown - 0.07, ID_breakdown*(10**6) + 10),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel(r"$V_{DS}$ (V)")
plt.ylabel(r"$I_D$ (µA)")
plt.title(r"$I_D-V_{DS}$ Breakdown Characteristic ($Q_f=1.242\times10^{10}$ cm$^{-2}$)")
plt.grid(True, alpha=0.75)
plt.legend()
plt.tight_layout()

plt.savefig(png_path, dpi=1000, bbox_inches="tight")
plt.savefig(pdf_path, bbox_inches="tight")

plt.show()