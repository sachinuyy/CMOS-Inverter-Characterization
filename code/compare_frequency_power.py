import numpy as np
import matplotlib.pyplot as plt
import csv

files = {
    "50 MHz": "simulation/power/power_50MHz.dat",
    "100 MHz": "simulation/power/dynamic_power_data.dat",
    "200 MHz": "simulation/power/power_200MHz.dat"
}

VDD = 5.0
START_TIME = 20e-9

results = []

for label, filename in files.items():

    data = np.loadtxt(filename, skiprows=1)

    time = data[:, 0]
    current = data[:, 3]

    # Power delivered by the supply
    power = -VDD * current

    # Exclude the initial 20 ns
    mask = time >= START_TIME

    t = time[mask]
    p = power[mask]

    # Signed average power over the selected interval
    avg_power = np.trapezoid(p, t) / (t[-1] - t[0])

    results.append((label, avg_power))

    print(f"\nFrequency: {label}")
    print(f"Measurement interval: {(t[-1]-t[0])*1e9:.2f} ns")
    print(f"Average supply power: {avg_power*1e6:.6f} uW")

# Save results
with open("results/frequency_power_comparison.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Frequency", "Average Supply Power (W)"])
    writer.writerows(results)

# Generate comparison graph
labels = [item[0] for item in results]
powers = [item[1] * 1e6 for item in results]

plt.figure(figsize=(8, 5))
plt.plot(labels, powers, marker="o")
plt.xlabel("Switching Frequency")
plt.ylabel("Average Supply Power (uW)")
plt.title("CMOS Inverter Power vs Switching Frequency")
plt.grid(True)
plt.tight_layout()

plt.savefig("graphs/frequency_power_comparison.png", dpi=300)
plt.show()

print("\nResults saved:")
print("results/frequency_power_comparison.csv")
print("graphs/frequency_power_comparison.png")
