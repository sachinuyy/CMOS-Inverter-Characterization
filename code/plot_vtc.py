import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Load ngspice simulation data
data = np.loadtxt("vtc_data.dat", skiprows=1)

vin = data[:, 1]
vout = data[:, 2]

# Plot Voltage Transfer Characteristic
plt.figure(figsize=(9, 6))
plt.plot(vin, vout, linewidth=2, label="CMOS Inverter")

plt.xlabel("Input Voltage (V)")
plt.ylabel("Output Voltage (V)")
plt.title("CMOS Inverter Voltage Transfer Characteristic")
plt.xlim(0, 5)
plt.ylim(0, 5)
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

# Save graph
Path("graphs").mkdir(exist_ok=True)
plt.savefig("graphs/cmos_inverter_vtc.png", dpi=300)
plt.show()

print("VTC graph generated successfully.")
print(f"Input voltage range: {vin.min():.2f} V to {vin.max():.2f} V")
print(f"Output voltage range: {vout.min():.2f} V to {vout.max():.2f} V")
