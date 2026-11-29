from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "E5 IdVg Data.csv"
df = pd.read_csv(csv_path)

# VDS = 0.05 V
x1 = df["VGS_005"]
y1 = df["ID_005"]

logy1 = np.log10(y1)

slope1 = np.gradient(logy1, x1)
imax1 = np.argmax(slope1)

lo1 = max(0, imax1 - 5)
hi1 = min(len(x1), imax1 + 5)

m1, c1 = np.polyfit(x1.iloc[lo1:hi1], logy1.iloc[lo1:hi1], 1)

ss1 = 1000 / m1

# VDS = 0.4 V
x2 = df["VGS_04"]
y2 = df["ID_04"]

logy2 = np.log10(y2)

slope2 = np.gradient(logy2, x2)
imax2 = np.argmax(slope2)

lo2 = max(0, imax2 - 5)
hi2 = min(len(x2), imax2 + 5)

m2, c2 = np.polyfit(x2.iloc[lo2:hi2], logy2.iloc[lo2:hi2], 1)

ss2 = 1000 / m2

# Plot
plt.figure(figsize=(10, 5))

plt.semilogy(x1, y1, linewidth=2, label=r"$V_{DS}$ = 0.05 V")
plt.semilogy(x2, y2, linewidth=2, label=r"$V_{DS}$ = 0.4 V")

# Short SS line - VDS = 0.05 V
xx1 = np.linspace(x1.iloc[lo1-1], x1.iloc[hi1+1], 50)

logyy1 = m1 * xx1 + c1
yy1 = 10 ** logyy1

plt.plot(xx1, yy1, "--")


# Short SS line - VDS = 0.4 V
xx2 = np.linspace(x2.iloc[lo2-1], x2.iloc[hi2+1], 50)

logyy2 = m2 * xx2 + c2
yy2 = 10 ** logyy2

plt.plot(xx2, yy2, "--")


plt.annotate(
    f"$V_{{DS}}$=0.05V\n"
    f"SS = {ss1:.2f} mV/dec",
    xy=(xx1[len(xx1)//2], yy1[len(yy1)//2]),
    xytext=(xx1[len(xx1)//2] - 0.35, yy1[len(yy1)//2] * 2),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.annotate(
    f"$V_{{DS}}$=0.4V\n"
    f"SS = {ss2:.1f} mV/dec",
    xy=(xx2[len(xx2)//2], yy2[len(yy2)//2]),
    xytext=(xx2[len(xx2)//2] - 0.3, yy2[len(yy2)//2]*2),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)


plt.xlabel("$V_{GS}$ (V)")
plt.ylabel("$I_D$ (A)")
plt.title("E5 $I_D$-$V_{GS}$ Characteristics - $V_{DS}$")

plt.xlim(0, 2)
plt.grid(True, alpha=0.5)
plt.legend()
plt.tight_layout()

plt.savefig(folder / "E5_IdVg_log_1000dpi.png", dpi=1000, bbox_inches="tight")
plt.savefig(folder / "E5_IdVg_log_vector.pdf", bbox_inches="tight")

plt.show()