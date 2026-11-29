from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "IdVd_tox.csv"
png_path = folder / "E10_1_IdVd_Comparison.png"
pdf_path = folder / "E10_1_IdVd_Comparison.pdf"

df = pd.read_csv(csv_path)

vd_tox5_15 = df["drain TotalCurrent(IdVd_n13_des) X"]
id_tox5_15 = df["drain TotalCurrent(IdVd_n13_des) Y"]*(1e3)

vd_tox5_0 = df["drain TotalCurrent(IdVd_n11_des) X"]
id_tox5_0 = df["drain TotalCurrent(IdVd_n11_des) Y"]*(1e3)

vd_tox6_15 = df["drain TotalCurrent(IdVd_n13_des_2) X"]
id_tox6_15 = df["drain TotalCurrent(IdVd_n13_des_2) Y"]*(1e3)

vd_tox6_0 = df["drain TotalCurrent(IdVd_n11_des_2) X"]
id_tox6_0 = df["drain TotalCurrent(IdVd_n11_des_2) Y"]*(1e3)

target_vd = 0.4

idx_tox5_15 = (vd_tox5_15 - target_vd).abs().idxmin()
idx_tox5_0 = (vd_tox5_0 - target_vd).abs().idxmin()
idx_tox6_15 = (vd_tox6_15 - target_vd).abs().idxmin()
idx_tox6_0 = (vd_tox6_0 - target_vd).abs().idxmin()

actual_vd_tox5_15 = vd_tox5_15.loc[idx_tox5_15]
actual_vd_tox5_0 = vd_tox5_0.loc[idx_tox5_0]
actual_vd_tox6_15 = vd_tox6_15.loc[idx_tox6_15]
actual_vd_tox6_0 = vd_tox6_0.loc[idx_tox6_0]

id_tox5_on = id_tox5_15.loc[idx_tox5_15]
id_tox5_off = id_tox5_0.loc[idx_tox5_0]
id_tox6_on = id_tox6_15.loc[idx_tox6_15]
id_tox6_off = id_tox6_0.loc[idx_tox6_0]

print(f"tox=5 nm, ID,on = {id_tox5_on:.6e} A")
print(f"tox=5 nm, ID,off = {id_tox5_off:.6e} A")
print(f"tox=6 nm, ID,on = {id_tox6_on:.6e} A")
print(f"tox=6 nm, ID,off = {id_tox6_off:.6e} A")

plt.figure(figsize=(10,5))

plt.plot(vd_tox5_0, id_tox5_0, linewidth=2, label=r"$t_{ox}=5$ nm, $V_{GS}=0$ V"); 
plt.scatter(actual_vd_tox5_0, id_tox5_off, s=50)

plt.plot(vd_tox5_15, id_tox5_15, linewidth=2, label=r"$t_{ox}=5$ nm, $V_{GS}=1.5$ V"); 
plt.scatter(actual_vd_tox5_15, id_tox5_on, s=50)

plt.plot(vd_tox6_0, id_tox6_0, linewidth=2, label=r"$t_{ox}=6$ nm, $V_{GS}=0$ V"); 
plt.scatter(actual_vd_tox6_0, id_tox6_off, s=50)

plt.plot(vd_tox6_15, id_tox6_15, linewidth=2, label=r"$t_{ox}=6$ nm, $V_{GS}=1.5$ V"); 
plt.scatter(actual_vd_tox6_15, id_tox6_on, s=50)

plt.annotate(
    rf"$t_{{ox}}=5$ nm" "\n"
    rf"$I_{{D,off}}={id_tox5_off:.3e}$ mA",
    xy=(actual_vd_tox5_0, id_tox5_off),
    xytext=(-125, 20),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.annotate(
    rf"$t_{{ox}}=5$ nm" "\n"
    rf"$I_{{D,on}}={id_tox5_on:.3e}$ mA",
    xy=(actual_vd_tox5_15, id_tox5_on),
    xytext=(-100, 20),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.annotate(
    rf"$t_{{ox}}=6$ nm" "\n"
    rf"$I_{{D,off}}={id_tox6_off:.3e}$ mA",
    xy=(actual_vd_tox6_0, id_tox6_off),
    xytext=(10, 25),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.annotate(
    rf"$t_{{ox}}=6$ nm" "\n"
    rf"$I_{{D,on}}={id_tox6_on:.3e}$ mA",
    xy=(actual_vd_tox6_15, id_tox6_on),
    xytext=(10, -40),
    textcoords="offset points",
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel(r"$V_{DS}$ (V)")
plt.ylabel(r"$I_D$ (mA)")
plt.title(r"$I_D-V_{DS}$ Characteristics: $t_{ox}$ Variation")
plt.grid(True, alpha=0.75)
plt.legend()
plt.tight_layout()

plt.savefig(png_path, dpi=1000, bbox_inches="tight")
plt.savefig(pdf_path, bbox_inches="tight")

plt.show()