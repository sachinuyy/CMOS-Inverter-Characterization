import numpy as np
import matplotlib.pyplot as plt

# Load simulation data
data = np.loadtxt("vtc_data.dat", skiprows=1)

vin = data[:, 1]
vout = data[:, 2]

# Calculate voltage gain using numerical differentiation
gain = np.gradient(vout, vin)

# Find maximum gain magnitude
index = np.argmax(np.abs(gain))

print("CMOS INVERTER VOLTAGE GAIN ANALYSIS")
print("-----------------------------------")
print(f"Maximum gain: {gain[index]:.4f}")
print(f"Input voltage at maximum gain: {vin[index]:.4f} V")

# Plot voltage gain
plt.figure(figsize=(9, 6))
plt.plot(vin, gain, linewidth=2)

plt.xlabel("Input Voltage (V)")
plt.ylabel("Voltage Gain (dVout/dVin)")
plt.title("CMOS Inverter Voltage Gain")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()

plt.savefig("graphs/voltage_gain.png", dpi=300)
plt.show()
