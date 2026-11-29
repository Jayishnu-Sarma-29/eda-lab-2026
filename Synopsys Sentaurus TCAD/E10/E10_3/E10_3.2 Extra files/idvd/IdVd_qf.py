from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "IdVd_Qf.csv"
png_path = folder / "E10_2_Qf_IdVd_Comparison.png"
pdf_path = folder / "E10_2_Qf_IdVd_Comparison.pdf"

df = pd.read_csv(csv_path)

vd_qf1_0 = df["drain TotalCurrent(IdVd_n11_des) X"]
id_qf1_0 = df["drain TotalCurrent(IdVd_n11_des) Y"]*(1e3)

vd_qf1_15 = df["drain TotalCurrent(IdVd_n13_des) X"]
id_qf1_15 = df["drain TotalCurrent(IdVd_n13_des) Y"]*(1e3)

vd_qf2_0 = df["drain TotalCurrent(IdVd_n11_des_2) X"]
id_qf2_0 = df["drain TotalCurrent(IdVd_n11_des_2) Y"]*(1e3)

vd_qf2_15 = df["drain TotalCurrent(IdVd_n13_des_2) X"]
id_qf2_15 = df["drain TotalCurrent(IdVd_n13_des_2) Y"]*(1e3)

target_vd = 0.4

idx_qf1_0 = (vd_qf1_0 - target_vd).abs().idxmin()
idx_qf1_15 = (vd_qf1_15 - target_vd).abs().idxmin()
idx_qf2_0 = (vd_qf2_0 - target_vd).abs().idxmin()
idx_qf2_15 = (vd_qf2_15 - target_vd).abs().idxmin()

actual_vd_qf1_0 = vd_qf1_0.loc[idx_qf1_0]
actual_vd_qf1_15 = vd_qf1_15.loc[idx_qf1_15]
actual_vd_qf2_0 = vd_qf2_0.loc[idx_qf2_0]
actual_vd_qf2_15 = vd_qf2_15.loc[idx_qf2_15]

id_qf1_off = id_qf1_0.loc[idx_qf1_0]
id_qf1_on = id_qf1_15.loc[idx_qf1_15]
id_qf2_off = id_qf2_0.loc[idx_qf2_0]
id_qf2_on = id_qf2_15.loc[idx_qf2_15]

print(f"Qf=1.242e10 cm^-2, ID,on = {id_qf1_on:.6e} A")
print(f"Qf=1.242e10 cm^-2, ID,off = {id_qf1_off:.6e} A")
print(f"Qf=0, ID,on = {id_qf2_on:.6e} A")
print(f"Qf=0, ID,off = {id_qf2_off:.6e} A")

plt.figure(figsize=(10,5))

plt.plot(vd_qf1_0, id_qf1_0, linewidth=2, label=r"$Q_f=1.242\times10^{10}$ cm$^{-2}$, $V_{GS}=0$ V"); 
plt.scatter(actual_vd_qf1_0, id_qf1_off, s=50)

plt.plot(vd_qf1_15, id_qf1_15, linewidth=2, label=r"$Q_f=1.242\times10^{10}$ cm$^{-2}$, $V_{GS}=1.5$ V"); 
plt.scatter(actual_vd_qf1_15, id_qf1_on, s=50)

plt.plot(vd_qf2_0, id_qf2_0, linewidth=2, label=r"$Q_f=0$ cm$^{-2}$, $V_{GS}=0$ V"); 
plt.scatter(actual_vd_qf2_0, id_qf2_off, s=50)

plt.plot(vd_qf2_15, id_qf2_15, linewidth=2, label=r"$Q_f=0$ cm$^{-2}$, $V_{GS}=1.5$ V"); 
plt.scatter(actual_vd_qf2_15, id_qf2_on, s=50)

plt.annotate(
    rf"$Q_f=1.242\times10^{{10}}$ cm$^{{-2}}$" "\n"
    rf"$I_{{D,off}}={id_qf1_off:.3e}$ mA",
    xy=(actual_vd_qf1_0, id_qf1_off),
    xytext=(-125, 20),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.annotate(
    rf"$Q_f=1.242\times10^{{10}}$ cm$^{{-2}}$" "\n"
    rf"$I_{{D,on}}={id_qf1_on:.3e}$ mA",
    xy=(actual_vd_qf1_15, id_qf1_on),
    xytext=(-125, 15),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.annotate(
    rf"$Q_f=0$ cm$^{-2}$" "\n"
    rf"$I_{{D,off}}={id_qf2_off:.3e}$ mA",
    xy=(actual_vd_qf2_0, id_qf2_off),
    xytext=(10, 25),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.annotate(
    rf"$Q_f=0$ cm$^{-2}$" "\n"
    rf"$I_{{D,on}}={id_qf2_on:.3e}$ mA",
    xy=(actual_vd_qf2_15, id_qf2_on),
    xytext=(10, -40),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel(r"$V_{DS}$ (V)")
plt.ylabel(r"$I_D$ (mA)")
plt.title(r"$I_D-V_{DS}$ Characteristics: $Q_f$ Variation")
plt.grid(True, alpha=0.75)
plt.legend()
plt.tight_layout()

plt.savefig(png_path, dpi=1000, bbox_inches="tight")
plt.savefig(pdf_path, bbox_inches="tight")

plt.show()