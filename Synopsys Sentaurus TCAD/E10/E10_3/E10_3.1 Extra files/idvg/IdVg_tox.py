from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "IdVg_tox.csv"
png_path = folder / "E10_1_IdVg_Comparison.png"
pdf_path = folder / "E10_1_IdVg_Comparison.pdf"

df = pd.read_csv(csv_path)

vgs_tox5 = df["drain TotalCurrent(IdVg_n14_des) X"]
id_tox5 = df["drain TotalCurrent(IdVg_n14_des) Y"]*(1e3)

vgs_tox6 = df["drain TotalCurrent(IdVg_n14_des_2) X"]
id_tox6 = df["drain TotalCurrent(IdVg_n14_des_2) Y"]*(1e3)

gm_tox5 = np.gradient(id_tox5, vgs_tox5)
imax_tox5 = np.argmax(gm_tox5)

lo_tox5 = max(0, imax_tox5 - 5)
hi_tox5 = min(len(vgs_tox5), imax_tox5 + 5)

m_tox5, c_tox5 = np.polyfit(vgs_tox5.iloc[lo_tox5:hi_tox5], id_tox5.iloc[lo_tox5:hi_tox5], 1)
vth_tox5 = -c_tox5 / m_tox5

gm_tox6 = np.gradient(id_tox6, vgs_tox6)
imax_tox6 = np.argmax(gm_tox6)

lo_tox6 = max(0, imax_tox6 - 5)
hi_tox6 = min(len(vgs_tox6), imax_tox6 + 5)

m_tox6, c_tox6 = np.polyfit(vgs_tox6.iloc[lo_tox6:hi_tox6], id_tox6.iloc[lo_tox6:hi_tox6], 1)
vth_tox6 = -c_tox6 / m_tox6

print(f"VTH, tox=5 nm = {vth_tox5:.6f} V")
print(f"VTH, tox=6 nm = {vth_tox6:.6f} V")

vgs_extrap_tox5 = np.linspace(vgs_tox5.iloc[hi_tox5], vth_tox5, 100)
id_extrap_tox5 = m_tox5 * vgs_extrap_tox5 + c_tox5

vgs_extrap_tox6 = np.linspace(vgs_tox6.iloc[hi_tox6], vth_tox6, 100)
id_extrap_tox6 = m_tox6 * vgs_extrap_tox6 + c_tox6

plt.figure(figsize=(10,5))

plt.plot(vgs_tox5, id_tox5, linewidth=2, label=r"$t_{ox}=5$ nm")
plt.plot(vgs_extrap_tox5, id_extrap_tox5, linewidth=1.5, linestyle=":")
plt.scatter(vth_tox5, 0, s=50)

plt.plot(vgs_tox6, id_tox6, linewidth=2, label=r"$t_{ox}=6$ nm")
plt.plot(vgs_extrap_tox6, id_extrap_tox6, linewidth=1.5, linestyle=":")
plt.scatter(vth_tox6, 0, s=50)

plt.annotate(
    rf"$t_{{ox}}=5$ nm" "\n"
    rf"$V_{{TH}}={vth_tox5:.3f}$ V",
    xy=(vth_tox5, 0),
    xytext=(vth_tox5 - 0.25, max(id_tox5) * 0.2),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.annotate(
    rf"$t_{{ox}}=6$ nm" "\n"
    rf"$V_{{TH}}={vth_tox6:.3f}$ V",
    xy=(vth_tox6, 0),
    xytext=(vth_tox6 + 0.3, max(id_tox6) * 0.35),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel("$V_{GS}$ (V)")
plt.ylabel(r"$I_D$ (mA)")
plt.title(r"$I_D-V_{GS}$ Characteristics: $t_{ox}$ Variation")
plt.grid(True, alpha=0.75)
plt.legend()
plt.tight_layout()

plt.savefig(png_path, dpi=1000, bbox_inches="tight")
plt.savefig(pdf_path, bbox_inches="tight")

plt.show()