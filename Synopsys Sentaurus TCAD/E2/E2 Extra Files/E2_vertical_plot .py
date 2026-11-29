from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
csv_path = folder/"E2_vertical_clean.csv"

df = pd.read_csv(csv_path)

x = df["X_um"]
y = df["DopingConcentration_cm^-3"]

max_idx = y.idxmax()

x_max = x.loc[max_idx]
y_max = y.loc[max_idx]

plt.figure(figsize=(10, 5))

plt.semilogy(x, y, linewidth=2, label="Vertical Cutline (Y=0.125µm)")

plt.scatter(x_max, y_max, s=50)

plt.annotate(
    f"Maximum Doping Concentration\n"
    f"= {y_max:.3e} cm$^{{-3}}$",
    xy=(x_max, y_max),
    xytext=(x_max + 0.025, y_max * 0.6),
    arrowprops=dict(arrowstyle="->"),
    fontsize=10,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

plt.xlabel("$X$ (µm)")
plt.ylabel("Doping Concentration (cm$^{-3}$)")
plt.title("E2 Vertical Cutline - Doping Concentration")

plt.grid(True, alpha=0.75)
plt.legend()
plt.tight_layout()

plt.savefig(folder/"E2_vertical_cutline.png", dpi=1000, bbox_inches="tight")
plt.savefig(folder/"E2_vertical_cutline.pdf", bbox_inches="tight")

plt.show()