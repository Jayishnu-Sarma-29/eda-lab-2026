from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "IdVd_tox.csv"
png_path = folder / "E10_1_tox6_IdVd.png"
pdf_path = folder / "E10_1_tox6_IdVd.pdf"

df = pd.read_csv(csv_path)

vd_15 = df["drain TotalCurrent(IdVd_n13_des_2) X"]
id_15 = df["drain TotalCurrent(IdVd_n13_des_2) Y"]*(1e3)

vd_0 = df["drain TotalCurrent(IdVd_n11_des_2) X"]
id_0 = df["drain TotalCurrent(IdVd_n11_des_2) Y"]*(1e3)

target_vd = 0.4

idx_15 = (vd_15 - target_vd).abs().idxmin()
idx_0 = (vd_0 - target_vd).abs().idxmin()

actual_vd_15 = vd_15.loc[idx_15]
actual_vd_0 = vd_0.loc[idx_0]

id_on = id_15.loc[idx_15]
id_off = id_0.loc[idx_0]

print(f"ID,on = {id_on:.6e} A")
print(f"ID,off = {id_off:.6e} A")

plt.figure(figsize=(10,5))

plt.plot(vd_0, id_0, linewidth=2, label=r"$V_{GS}=0$ V")

plt.scatter(actual_vd_0, id_off, s=50)

plt.plot(vd_15, id_15, linewidth=2, label=r"$V_{GS}=1.5$ V")

plt.scatter(actual_vd_15, id_on, s=50)

plt.annotate(
    rf"$I_{{D,off}}={id_off:.3e}$ mA",
    xy=(actual_vd_0, id_off),
    xytext=(-125, 20),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.annotate(
    rf"$I_{{D,on}}={id_on:.3e}$ mA",
    xy=(actual_vd_15, id_on),
    xytext=(15, -25),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel(r"$V_{DS}$ (V)")
plt.ylabel(r"$I_D$ (mA)")
plt.title(r"$I_D-V_{DS}$ Characteristic ($t_{ox}=6$ nm)")
plt.grid(True, alpha=0.75)
plt.legend()
plt.tight_layout()

plt.savefig(png_path, dpi=1000, bbox_inches="tight")
plt.savefig(pdf_path, bbox_inches="tight")

plt.show()