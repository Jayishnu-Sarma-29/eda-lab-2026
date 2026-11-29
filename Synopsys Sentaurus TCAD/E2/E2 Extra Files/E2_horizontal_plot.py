from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder / "E2_horizontal_cutline_clean.csv"

df = pd.read_csv(csv_path)

x = df["Y_um"]
y = df["DopingConcentration_cm^-3"]

zero_crossings = []
for i in range(len(y) - 1):
    if (y[i] > 0 and y[i + 1] < 0) or (y[i] < 0 and y[i + 1] > 0):
        # Linear interpolation
        x_zero = x[i] + (0 - y[i]) * (x[i + 1] - x[i]) / (y[i + 1] - y[i])
        zero_crossings.append(x_zero)

x1 = zero_crossings[0]
x2 = zero_crossings[1]
distance = x2 - x1

plt.figure(figsize=(8, 6))

plt.plot(x, y, linewidth=2, label="Horizontal Cutline (X=0.008µm)")

plt.scatter([x1, x2], [0, 0], s=50)

plt.annotate(
    f"Y={x1*(10**3):.2f} nm",
    xy=(x1, 0),
    xytext=(x1 - 0.04, -5e18),
    arrowprops=dict(arrowstyle="->")
)

plt.annotate(
    f"Y = {x2*(10**3):.2f} nm",
    xy=(x2, 0),
    xytext=(x2 + 0.005, -5e18),
    arrowprops=dict(arrowstyle="->")
)

plt.annotate(
    "",
    xy=(x1, 1.0e18),
    xytext=(x2, 1.0e18),
    arrowprops=dict(arrowstyle="<->", linewidth=1.8)
)

plt.text(
    (x1 + x2) / 2,
    4e18,
    f"{distance*(10**3):.2f} nm",
    ha="center",
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel("Y (µm)")
plt.ylabel("Doping Concentration (cm$^{-3}$)")
plt.title("E2 Horizontal Cutline - Doping Concentration")
plt.grid(True, alpha=0.5)
plt.legend()
plt.tight_layout()

plt.savefig(folder/"E2_horizontal_cutline.png", dpi=1000, bbox_inches="tight")
plt.savefig(folder/"E2_horizontal_cutline.pdf", bbox_inches="tight")

plt.show()