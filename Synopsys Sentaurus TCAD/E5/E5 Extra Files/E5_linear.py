from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "E5 IdVg Data.csv"
df = pd.read_csv(csv_path)

#VDS = 0.05 V
x1 = df["VGS_005"]
y1 = df["ID_005"]

gm1 = np.gradient(y1, x1)
imax1 = np.argmax(gm1)

lo1 = max(0, imax1 - 5)
hi1 = min(len(x1), imax1 + 5)

m1, c1 = np.polyfit(x1[lo1:hi1], y1[lo1:hi1], 1)
vth1 = -c1 / m1

#VDS = 0.4 V
x2 = df["VGS_04"]
y2 = df["ID_04"]

gm2 = np.gradient(y2, x2)
imax2 = np.argmax(gm2)

lo2 = max(0, imax2 - 5)
hi2 = min(len(x2), imax2 + 5)

m2, c2 = np.polyfit(x2[lo2:hi2], y2[lo2:hi2], 1)
vth2 = -c2 / m2


plt.figure(figsize=(10,5))

plt.plot(x1, y1, linewidth=2, label=r"$V_{DS}$ = 0.05 V")
plt.plot(x2, y2, linewidth=2, label=r"$V_{DS}$ = 0.4 V")

xx1 = np.linspace(x1.iloc[hi1], vth1, 100)
yy1 = m1 * xx1 + c1
plt.plot(xx1, yy1, alpha=0.8, linestyle=":")
plt.scatter(vth1, 0, s=50)

xx2 = np.linspace(x2.iloc[hi2], vth2, 100)
yy2 = m2 * xx2 + c2
plt.plot(xx2, yy2, alpha=0.8, linestyle=":")
plt.scatter(vth2, 0, s=50)

# VTH labels
plt.annotate(
    f"$V_{{DS}}$=0.05V\n"
    f"$V_{{TH}}$={vth1:.3f}V",
    xy=(vth1, 0),
    xytext=(vth1 - 0.5, 8e-5),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.annotate(
    f"$V_{{DS}}$=0.4V\n"
    f"$V_{{TH}}$={vth2:.3f}V",
    xy=(vth2, 0),
    xytext=(vth2 - 0.4, 2e-4),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel("$V_{GS}$ (V)")
plt.ylabel("$I_D$ (A)")
plt.title("E5 $I_D$-$V_{GS}$ Characteristics - $V_{DS}$")
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig(folder / "E5_IdVg_linear_1000dpi.png", dpi=1000, bbox_inches="tight")
plt.savefig(folder / "E5_IdVg_linear_vector.pdf", bbox_inches="tight")

plt.show()