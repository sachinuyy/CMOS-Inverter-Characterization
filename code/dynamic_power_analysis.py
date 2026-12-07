import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt(
    "simulation/power/dynamic_power_data.dat",
    skiprows=1
)

time = data[:, 0]
vin = data[:, 1]
vout = data[:, 2]
ivdd = data[:, 3]

VDD = 5.0

# Supply power delivered by the voltage source
power = -VDD * ivdd

# Exclude the first 10 ns
start_time = 10e-9
mask = time >= start_time

t = time[mask]
p = power[mask]

# Time-averaged power using numerical integration
average_power = np.trapezoid(p, t) / (t[-1] - t[0])

print("\nCMOS INVERTER DYNAMIC POWER ANALYSIS")
print("------------------------------------")
print(f"Simulation samples: {len(time)}")
print(f"Analysis interval: {(t[-1]-t[0])*1e9:.2f} ns")
print(f"Minimum supply power: {np.min(p)*1e6:.6f} uW")
print(f"Maximum supply power: {np.max(p)*1e6:.6f} uW")
print(f"Average supply power: {average_power*1e6:.6f} uW")

# Plot instantaneous supply power
plt.figure(figsize=(10, 5))
plt.plot(t * 1e9, p * 1e6)
plt.xlabel("Time (ns)")
plt.ylabel("Supply Power (uW)")
plt.title("CMOS Inverter Instantaneous Supply Power")
plt.grid(True)
plt.tight_layout()

plt.savefig("graphs/dynamic_power.png", dpi=300)
plt.show()

print("\nGraph saved: graphs/dynamic_power.png")
