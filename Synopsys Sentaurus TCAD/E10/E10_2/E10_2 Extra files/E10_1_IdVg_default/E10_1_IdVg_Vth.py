from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "IdVg_tox.csv"
png_path = folder / "E10_1_tox5_IdVg_VTH.png"
pdf_path = folder / "E10_1_tox5_IdVg_VTH.pdf"

df = pd.read_csv(csv_path)

vgs = df["drain TotalCurrent(IdVg_n14_des) X"]
idrain = df["drain TotalCurrent(IdVg_n14_des) Y"]*(1e3)

gm = np.gradient(idrain, vgs)
imax = np.argmax(gm)

lo = max(0, imax - 5)
hi = min(len(vgs), imax + 5)

m, c = np.polyfit(vgs[lo:hi], idrain[lo:hi], 1)
vth = -c / m

print(f"VTH = {vth:.6f} V")

vgs_extrap = np.linspace(vgs.iloc[hi], vth, 100)
id_extrap = m * vgs_extrap + c

plt.figure(figsize=(10,5))

plt.plot(vgs, idrain, linewidth=2, label=r"$Q_f=0$ cm$^{-2}$")

plt.plot(vgs_extrap, id_extrap,linewidth=1.5, linestyle=":")

plt.scatter(vth, 0, s=50)

plt.annotate(
    rf"$V_{{TH}}={vth:.3f}$ V",
    xy=(vth, 0),
    xytext=(vth-0.25, max(idrain) * 0.2),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel("$V_{GS}$ (V)")
plt.ylabel(r"$I_D$ (mA)")
plt.title(r"$I_D-V_{GS}$ Characteristic ($Q_f=0$ cm$^{-2}$)")
plt.grid(True, alpha=0.75)
plt.legend()
plt.tight_layout()

plt.savefig(png_path, dpi=200, bbox_inches="tight")
plt.savefig(pdf_path, bbox_inches="tight")

plt.show()