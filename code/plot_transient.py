import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Load transient simulation data
data = np.loadtxt(
    "simulation/transient/transient_data.dat",
    skiprows=1
)

time = data[:, 0] * 1e9  # Convert seconds to ns
vin = data[:, 1]
vout = data[:, 2]

# Plot input and output waveforms
plt.figure(figsize=(11, 6))

plt.plot(time, vin, linewidth=1.8, label="Input Voltage")
plt.plot(time, vout, linewidth=1.8, label="Output Voltage")

plt.xlabel("Time (ns)")
plt.ylabel("Voltage (V)")
plt.title("CMOS Inverter Transient Response")
plt.xlim(0, 20)
plt.ylim(-0.2, 5.5)
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

Path("graphs").mkdir(exist_ok=True)
plt.savefig("graphs/transient_response.png", dpi=300)
plt.show()

print("TRANSIENT RESPONSE ANALYSIS")
print("---------------------------")
print(f"Simulation duration: {time.max():.2f} ns")
print(f"Number of samples: {len(time)}")
print(f"Input voltage range: {vin.min():.2f} to {vin.max():.2f} V")
print(f"Output voltage range: {vout.min():.2f} to {vout.max():.2f} V")
print("Graph saved: graphs/transient_response.png")
