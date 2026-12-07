import numpy as np
import matplotlib.pyplot as plt
import csv
from pathlib import Path

configs = {
    "A: PMOS W=10 um": "simulation/sizing/vtc_A.dat",
    "B: PMOS W=20 um": "simulation/sizing/vtc_B.dat",
    "C: PMOS W=30 um": "simulation/sizing/vtc_C.dat"
}

plt.figure(figsize=(10, 6))
results = []

for label, filepath in configs.items():

    data = np.loadtxt(filepath, skiprows=1)
    vin = data[:, 1]
    vout = data[:, 2]

    # Plot VTC
    plt.plot(vin, vout, linewidth=2, label=label)

    # Find Vin = Vout crossing
    difference = vin - vout
    crossings = np.where(
        difference[:-1] * difference[1:] <= 0
    )[0]

    if len(crossings) == 0:
        print(f"Crossing not found for {label}")
        continue

    i = crossings[0]

    # Linear interpolation
    x1, x2 = vin[i], vin[i + 1]
    y1, y2 = difference[i], difference[i + 1]

    vm = x1 - y1 * (x2 - x1) / (y2 - y1)

    results.append([label, vm])

    print(f"{label}")
    print(f"  Switching threshold: {vm:.6f} V")

plt.xlabel("Input Voltage (V)")
plt.ylabel("Output Voltage (V)")
plt.title("CMOS Inverter VTC for Different PMOS Widths")
plt.xlim(0, 5)
plt.ylim(0, 5)
plt.grid(True, linestyle="--", alpha=0.6)
plt.legend()
plt.tight_layout()

Path("graphs").mkdir(exist_ok=True)
Path("results").mkdir(exist_ok=True)

plt.savefig("graphs/sizing_comparison.png", dpi=300)
plt.show()

# Save extracted thresholds
with open("results/sizing_thresholds.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Configuration", "Switching Threshold (V)"])
    writer.writerows(results)

print("\nComparison graph saved.")
print("Threshold results saved.")
