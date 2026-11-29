from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "E10_2_Qf_tox5_IdVd.csv"
png_path = folder / "E10_2_Qf_tox5_IdVd.png"
pdf_path = folder / "E10_2_Qf_tox5_IdVd.pdf"

df = pd.read_csv(csv_path)

vds = df["VDS_V"]

id_0 = df["ID_VGS_0_A"]*(1e3)
id_15 = df["ID_VGS_1p5_A"]*(1e3)

target_vd = 0.4

idx_0 = (vds - target_vd).abs().idxmin()
idx_15 = (vds - target_vd).abs().idxmin()

actual_vd_0 = vds.loc[idx_0]
actual_vd_15 = vds.loc[idx_15]

id_off = id_0.loc[idx_0]
id_on = id_15.loc[idx_15]

print(f"ID,on = {id_on:.6e} A")
print(f"ID,off = {id_off:.6e} A")

plt.figure(figsize=(10,5))

plt.plot(vds, id_0, linewidth=2, label=r"$V_{GS}=0$ V")

plt.scatter(actual_vd_0, id_off, s=50)

plt.plot(vds, id_15, linewidth=2, label=r"$V_{GS}=1.5$ V")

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
plt.title(r"$I_D-V_{DS}$ Characteristic ($Q_f=1.242\times10^{10}$ cm$^{-2}$)")
plt.grid(True, alpha=0.75)
plt.legend()
plt.tight_layout()

plt.savefig(png_path, dpi=1000, bbox_inches="tight")
plt.savefig(pdf_path, bbox_inches="tight")

plt.show()