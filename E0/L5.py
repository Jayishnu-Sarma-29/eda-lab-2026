
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

folder = Path(__file__).resolve().parent

df1 = pd.read_csv(folder / "25EC01008_INV_VTCold.txt", sep='\t')
df2 = pd.read_csv(folder / "25EC01008_INV_VTCnew.txt", sep='\t')

VDD = 5

plt.figure(figsize=(7, 5))

plt.plot(df1["Vin"]/VDD, df1["V(vout)"]/VDD, label="65 nm CMOS Inverter")
plt.plot(df2["Vin"]/VDD, df2["V(vout)"]/VDD, label="Discrete CMOS Inverter")

plt.xlabel("$V_{IN}/V_{DD}$")
plt.ylabel("$V_{OUT}/V_{DD}$")
plt.title("Normalized VTC Comparison")
plt.xlim(0, 1)
plt.ylim(0, 1)
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig(folder / "25EC01008_INV_L5.png", dpi=300)
plt.show()