
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent

csv_path = folder / "S3_IdVd.txt"
png_path = folder / "S3_IdVd.png"
pdf_path = folder / "S3_IdVd.pdf"

df = pd.read_csv(csv_path, sep=r"\s+")

curves = {
    0.3: "Id(M1)",
    0.6: "Id(M2)",
    0.9: "Id(M3)",
    1.5: "Id(M4)",
}

plt.figure(figsize=(10, 5))

for vgs, id_col in curves.items():
    vds = df["Vd"].to_numpy()
    idrain = df[id_col].to_numpy() * 1e3

    plt.plot(vds, idrain, linewidth=2, label=fr"$V_{{GS}}={vgs}\ \mathrm{{V}}$")

vds_col = df["Vd"].to_numpy()
id_col = df["Id(M4)"].to_numpy() * 1e3

vds_sat = vds_col >= 0.8
vds_sat_values = vds_col[vds_sat]
id_sat = id_col[vds_sat]

gds, intercept = np.polyfit(vds_sat_values, id_sat, 1)
ro = 1 / (gds * 1e-3)
ro_kohm = ro / 1000

id_fit = gds * vds_sat_values + intercept

plt.plot(vds_sat_values, id_fit, "--", linewidth=2.5, label="Saturation slope")

x_text = 0.9
y_text = gds * x_text + intercept

plt.annotate(
    f"$g_{{ds}}$={gds:.3f} mS/$\\mu$m\n"
    f"$r_o$={ro_kohm:.2f} k$\\Omega\\cdot\\mu$m",
    xy=(x_text, y_text),
    xytext=(x_text + 0.05, y_text - 0.3),
    arrowprops=dict(arrowstyle="->"),
    fontsize=11,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel(r"$V_{DS}$ (V)", fontsize=12)
plt.ylabel(r"$I_D$ (mA/$\mu$m)", fontsize=12)

plt.title(r"S3: $I_D-V_{DS}$ Output Characteristics")

plt.grid(True, alpha=0.3)
plt.legend()

plt.tight_layout()

plt.savefig(png_path, dpi=1000, bbox_inches="tight")
plt.savefig(pdf_path, bbox_inches="tight")

print(f"gds = {gds:.6f} mS/um")
print(f"ro = {ro:.3f} ohm.um")
print(f"ro = {ro_kohm:.3f} kOhm.um")

print(f"\nSaved PNG: {png_path}")
print(f"Saved PDF: {pdf_path}")

plt.show()