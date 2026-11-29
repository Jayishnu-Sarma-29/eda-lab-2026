from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "IdVg_Qf.csv"
png_path = folder / "E10_2_IdVg_Comparison.png"
pdf_path = folder / "E10_2_IdVg_Comparison.pdf"

df = pd.read_csv(csv_path)

vgs_qf1 = df["drain TotalCurrent(IdVg_n14_des) X"]
id_qf1 = df["drain TotalCurrent(IdVg_n14_des) Y"]*(1e3)

vgs_qf2 = df["drain TotalCurrent(IdVg_n14_des_2) X"]
id_qf2 = df["drain TotalCurrent(IdVg_n14_des_2) Y"]*(1e3)

gm_qf1 = np.gradient(id_qf1, vgs_qf1)
imax_qf1 = np.argmax(gm_qf1)

lo_qf1 = max(0, imax_qf1 - 5)
hi_qf1 = min(len(vgs_qf1), imax_qf1 + 5)

m_qf1, c_qf1 = np.polyfit(vgs_qf1.iloc[lo_qf1:hi_qf1], id_qf1.iloc[lo_qf1:hi_qf1], 1)
vth_qf1 = -c_qf1 / m_qf1

gm_qf2 = np.gradient(id_qf2, vgs_qf2)
imax_qf2 = np.argmax(gm_qf2)

lo_qf2 = max(0, imax_qf2 - 5)
hi_qf2 = min(len(vgs_qf2), imax_qf2 + 5)

m_qf2, c_qf2 = np.polyfit(vgs_qf2.iloc[lo_qf2:hi_qf2], id_qf2.iloc[lo_qf2:hi_qf2], 1)
vth_qf2 = -c_qf2 / m_qf2

print(f"VTH, Qf=1.242e10 cm^-2 = {vth_qf1:.6f} V")
print(f"VTH, Qf=0 = {vth_qf2:.6f} V")

vgs_extrap_qf1 = np.linspace(vgs_qf1.iloc[hi_qf1], vth_qf1, 100)
id_extrap_qf1 = m_qf1 * vgs_extrap_qf1 + c_qf1

vgs_extrap_qf2 = np.linspace(vgs_qf2.iloc[hi_qf2], vth_qf2, 100)
id_extrap_qf2 = m_qf2 * vgs_extrap_qf2 + c_qf2

plt.figure(figsize=(10,5))

plt.plot(vgs_qf1, id_qf1, linewidth=2, label=r"$Q_f=1.242\times10^{10}$ cm$^{-2}$")
plt.plot(vgs_extrap_qf1, id_extrap_qf1, linewidth=1.5, linestyle=":")
plt.scatter(vth_qf1, 0, s=50)

plt.plot(vgs_qf2, id_qf2, linewidth=2, label=r"$Q_f=0$ cm$^{-2}$")
plt.plot(vgs_extrap_qf2, id_extrap_qf2, linewidth=1.5, linestyle=":")
plt.scatter(vth_qf2, 0, s=50)

plt.annotate(
    rf"$Q_f=1.242\times10^{{10}}$ cm$^{{-2}}$" "\n"
    rf"$V_{{TH}}={vth_qf1:.3f}$ V",
    xy=(vth_qf1, 0),
    xytext=(vth_qf1 - 0.25, max(id_qf1) * 0.2),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.annotate(
    rf"$Q_f=0$ cm$^{-2}$" "\n"
    rf"$V_{{TH}}={vth_qf2:.3f}$ V",
    xy=(vth_qf2, 0),
    xytext=(vth_qf2 + 0.5, max(id_qf2) * 1e-4),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel("$V_{GS}$ (V)")
plt.ylabel(r"$I_D$ (mA)")
plt.title(r"$I_D-V_{GS}$ Characteristics: $Q_f$ Variation")
plt.grid(True, alpha=0.75)
plt.legend()
plt.tight_layout()

plt.savefig(png_path, dpi=1000, bbox_inches="tight")
plt.savefig(pdf_path, bbox_inches="tight")

plt.show()