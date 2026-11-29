from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent
txt_path = folder / "S2_IdVg.txt"

lines = txt_path.read_text().splitlines()
curves = {}
current_step = None
rows = []

for line in lines:
    if "Step Information" in line:
        if current_step is not None and rows:
            curves[current_step] = pd.DataFrame(rows, columns=["vgs", "id"])
        rows = []
        current_step = "0.05" if "50m" in line else "1.1"
    elif current_step is not None:
        parts = line.split()
        if len(parts) >= 2:
            try:
                rows.append((float(parts[0]), float(parts[1])))
            except ValueError:
                pass

if current_step is not None and rows:
    curves[current_step] = pd.DataFrame(rows, columns=["vgs", "id"])

if "0.05" not in curves or "1.1" not in curves:
    raise ValueError("Could not find both VDS steps. Check that S2_IdVg.txt is the LTspice stepped export.")

x1 = curves["0.05"]["vgs"].to_numpy()
y1 = curves["0.05"]["id"].to_numpy()
x2 = curves["1.1"]["vgs"].to_numpy()
y2 = curves["1.1"]["id"].to_numpy()

gm1 = np.gradient(y1, x1)
imax1 = np.argmax(gm1)
lo1 = max(0, imax1 - 5)
hi1 = min(len(x1), imax1 + 6)
m1, c1 = np.polyfit(x1[lo1:hi1], y1[lo1:hi1], 1)
vth_lin = -c1 / m1
vgs_gm = x1[imax1]
id_gm = y1[imax1]

criterion = 100e-9 * (1.0 / 0.065)
vth_cc_005 = np.interp(criterion, y1, x1)
vth_cc_11 = np.interp(criterion, y2, x2)
dibl = (vth_cc_005 - vth_cc_11) / (1.1 - 0.05) * 1000

ion = np.interp(1.1, x2, y2)
ioff = np.interp(0.0, x2, y2)

fig, ax = plt.subplots(1, 2, figsize=(13, 5.5))

ax[0].plot(x1, y1 * 1e3, linewidth=2, label=r"$V_{DS}=0.05$ V")
ax[0].plot(x2, y2 * 1e3, linewidth=2, label=r"$V_{DS}=1.1$ V")

xx = np.linspace(vth_lin, vgs_gm, 150)
yy = m1 * xx + c1
ax[0].plot(xx, yy * 1e3, linestyle=":", linewidth=1.8, label="Tangent at maximum $g_m$")
ax[0].axvline(vgs_gm, linestyle=":", linewidth=1, alpha=0.7)
ax[0].scatter([vgs_gm], [id_gm * 1e3], s=45, zorder=5)
ax[0].scatter([vth_lin], [0], s=55, zorder=5)
ax[0].axvline(vth_lin, linestyle="--", linewidth=1, alpha=0.7)

ax[0].annotate(
    f"$V_{{TH,lin}}$ = {vth_lin:.3f} V",
    xy=(vth_lin, 0),
    xytext=(vth_lin + 0.04, 0.18),
    arrowprops=dict(arrowstyle="->"),
    fontsize=9,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

ax[0].annotate(
    f"$I_{{ON}}$ = {ion * 1e3:.3f} mA",
    xy=(1.1, ion * 1e3),
    xytext=(0.69, ion * 1e3 * 0.82),
    arrowprops=dict(arrowstyle="->"),
    fontsize=9,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

ax[0].annotate(
    f"$I_{{OFF}}$ = {ioff * 1e9:.2f} nA",
    xy=(0, ioff * 1e3),
    xytext=(0.08, 0.055),
    arrowprops=dict(arrowstyle="->"),
    fontsize=9,
    bbox=dict(boxstyle="round", facecolor="white", alpha=0.85)
)

ax[0].set_xlabel(r"$V_{GS}$ (V)")
ax[0].set_ylabel(r"$I_D$ (mA/$\mu$m)")
ax[0].set_title(r"Linear scale: $I_D$–$V_{GS}$")
ax[0].grid(True)
ax[0].legend()

ax[1].semilogy(x1, y1, linewidth=2, label=r"$V_{DS}=0.05$ V")
ax[1].semilogy(x2, y2, linewidth=2, label=r"$V_{DS}=1.1$ V")
ax[1].axvline(vth_cc_005, linestyle=":", linewidth=1.2, label=r"$V_{TH,cc}$ at 50 mV")
ax[1].axvline(vth_cc_11, linestyle=":", linewidth=1.2, label=r"$V_{TH,cc}$ at 1.1 V")
ax[1].set_xlabel(r"$V_{GS}$ (V)")
ax[1].set_ylabel(r"$I_D$ (A/$\mu$m)")
ax[1].set_title(r"Log scale: $I_D$–$V_{GS}$")
ax[1].grid(True, which="both")
ax[1].legend()

fig.suptitle("S2 Transfer Characteristics", fontsize=14)
fig.tight_layout()
fig.savefig(folder / "S2_IdVg_Linear_Log.png", dpi=300, bbox_inches="tight")
fig.savefig(folder / "S2_IdVg_Linear_Log.pdf", bbox_inches="tight")
plt.show()

print(f"VTH,lin (tangent at maximum gm, VDS=0.05 V): {vth_lin:.6f} V")
print(f"VTH,cc (VDS=0.05 V): {vth_cc_005:.6f} V")
print(f"VTH,cc (VDS=1.1 V): {vth_cc_11:.6f} V")
print(f"DIBL: {dibl:.2f} mV/V")
print(f"ION (VGS=1.1 V, VDS=1.1 V): {ion * 1e3:.6f} mA/um")
print(f"IOFF (VGS=0 V, VDS=1.1 V): {ioff * 1e9:.6f} nA/um")
