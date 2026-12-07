import numpy as np
import matplotlib.pyplot as plt
import csv

files = {
    "5 fF": "simulation/power/power_5fF.dat",
    "10 fF": "simulation/power/dynamic_power_data.dat",
    "20 fF": "simulation/power/power_20fF.dat"
}

VDD = 5.0
START_TIME = 10e-9

results = []

for label, filename in files.items():

    data = np.loadtxt(filename, skiprows=1)

    time = data[:, 0]
    current = data[:, 3]

    # Power delivered by the supply
    power = -VDD * current

    # Analyze after the initial 10 ns
    mask = time >= START_TIME

    t = time[mask]
    p = power[mask]

    # Signed time-average supply power
    avg_power = np.trapezoid(p, t) / (t[-1] - t[0])

    results.append((label, avg_power))

    print(f"\nLoad capacitance: {label}")
    print(f"Average supply power: {avg_power*1e6:.6f} uW")

# Save numerical results
with open("results/load_power_comparison.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Load Capacitance", "Average Supply Power (W)"])
    writer.writerows(results)

# Plot comparison
labels = [item[0] for item in results]
powers = [item[1] * 1e6 for item in results]

plt.figure(figsize=(8, 5))
plt.plot(labels, powers, marker="o")
plt.xlabel("Load Capacitance")
plt.ylabel("Average Supply Power (uW)")
plt.title("CMOS Inverter Power vs Load Capacitance")
plt.grid(True)
plt.tight_layout()

plt.savefig("graphs/load_power_comparison.png", dpi=300)
plt.show()

print("\nResults saved:")
print("results/load_power_comparison.csv")
print("graphs/load_power_comparison.png")
