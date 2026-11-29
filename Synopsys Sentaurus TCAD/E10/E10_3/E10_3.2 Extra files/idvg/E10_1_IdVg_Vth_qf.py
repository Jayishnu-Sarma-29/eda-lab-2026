from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "E10_2_Qf_tox5_IdVg.csv"
png_path = folder / "E10_2_Qf_tox5_IdVg_VTH.png"
pdf_path = folder / "E10_2_Qf_tox5_IdVg_VTH.pdf"

df = pd.read_csv(csv_path)

vgs = df["VGS_V"]
idrain = df["ID_A"]*(1e3)

gm = np.gradient(idrain, vgs)
imax = np.argmax(gm)

lo = max(0, imax - 5)
hi = min(len(vgs), imax + 5)

m, b = np.polyfit(vgs.iloc[lo:hi], idrain.iloc[lo:hi], 1)
vth = -b / m

print(f"VTH = {vth:.6f} V")

vgs_extrap = np.linspace(vgs.iloc[hi], vth, 100)
id_extrap = m * vgs_extrap + b

plt.figure(figsize=(10,5))

plt.plot(vgs, idrain, linewidth=2, label=r"$Q_f=1.693\times10^{10}$ cm$^{-2}$")

plt.plot(vgs_extrap, id_extrap, alpha=0.8, linestyle=":")

plt.scatter(vth, 0, s=50)

plt.annotate(
    rf"$V_{{TH}}={vth:.3f}$ V",
    xy=(vth, 0),
    xytext=(vth - 0.25, max(idrain) * 0.2),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel("$V_{GS}$ (V)")
plt.ylabel(r"$I_D$ (mA)")
plt.title(r"$I_D-V_{GS}$ Characteristic ($Q_f=1.693\times10^{10}$ cm$^{-2}$)")
plt.grid(True, alpha=0.75)
plt.legend()
plt.tight_layout()

plt.savefig(png_path, dpi=1000, bbox_inches="tight")
plt.savefig(pdf_path, bbox_inches="tight")

plt.show()