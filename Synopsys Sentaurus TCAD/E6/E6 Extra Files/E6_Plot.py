from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent

csv_path = folder / "E6 IdVd.csv"
png_path = folder / "E6_IdVd.png"
pdf_path = folder / "E6_IdVd.pdf"

df = pd.read_csv(csv_path)

# Column mapping
# n11 -> VGS = 0.3 V
# n13 -> VGS = 0.6 V
# n16 -> VGS = 0.9 V
# n19 -> VGS = 1.5 V

curves = {
    0.3: (
        "drain TotalCurrent(IdVd_n11_des) X",
        "drain TotalCurrent(IdVd_n11_des) Y",
    ),
    0.6: (
        "drain TotalCurrent(IdVd_n13_des) X",
        "drain TotalCurrent(IdVd_n13_des) Y",
    ),
    0.9: (
        "drain TotalCurrent(IdVd_n16_des) X",
        "drain TotalCurrent(IdVd_n16_des) Y",
    ),
    1.5: (
        "drain TotalCurrent(IdVd_n19_des) X",
        "drain TotalCurrent(IdVd_n19_des) Y",
    ),
}

plt.figure(figsize=(10, 5))

for vgs, (vds_col, id_col) in curves.items():
    vds = df[vds_col]
    idrain = df[id_col]

    plt.plot(vds, idrain, linewidth=2, label=fr"$V_{{GS}}={vgs}V$")

# gd and ro for VGS = 1.5 V

vds_col, id_col = curves[1.5]

vds = df[vds_col]
idrain = df[id_col]

gd_all = np.gradient(idrain, vds)

vds_sat = vds[vds >= 0.8]
id_sat = idrain[vds >= 0.8]

gd, intercept = np.polyfit(vds_sat, id_sat, 1)
ro = 1 / gd
ro_kohm = ro / 1000


id_fit = gd * vds_sat + intercept

plt.plot(vds_sat, id_fit, "--", linewidth=2.5, label="Saturation slope")

x_text = 0.9
y_text = gd * x_text + intercept
plt.annotate(
    f"$g_d$={gd:.3e} S/µm\n"
    fr"$r_o={ro_kohm:.2f}\ \mathrm{{k\Omega\cdot\mu m}}$",
    xy=(x_text, y_text),
    xytext=(x_text - 0.3, y_text-0.00001),
    arrowprops=dict(arrowstyle="->"),
    fontsize=11,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)


# ------------------------------------------------------------
# Formatting
# ------------------------------------------------------------
plt.xlabel(r"$V_{DS}$ (V)", fontsize=12)
plt.ylabel(r"$I_D$ (A/$\mu$m)", fontsize=12)

plt.title(r"$I_D-V_{DS}$ Output Characteristics")

plt.grid(True, alpha=0.3)
plt.legend()

plt.xlim(left=0)
plt.ylim(bottom=0)

plt.tight_layout()


# ------------------------------------------------------------
# Save
# ------------------------------------------------------------
plt.savefig(png_path, dpi=300, bbox_inches="tight")
plt.savefig(pdf_path, bbox_inches="tight")


# ------------------------------------------------------------
# Print calculated values
# ------------------------------------------------------------
print(f"gd = {gd:.6e} S/um")
print(f"ro = {ro:.6f} ohm.um")
print(f"ro = {ro_kohm:.3f} kOhm.um")

print(f"\nSaved PNG: {png_path}")
print(f"Saved PDF: {pdf_path}")


plt.show()