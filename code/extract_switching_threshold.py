import numpy as np

data = np.loadtxt("vtc_data.dat", skiprows=1)

vin = data[:, 1]
vout = data[:, 2]

difference = vin - vout

# Locate the sign change around Vin = Vout
crossings = np.where(np.diff(np.sign(difference)) != 0)[0]

if len(crossings) == 0:
    print("Switching threshold not found.")
else:
    i = crossings[0]

    # Linear interpolation
    x1, x2 = vin[i], vin[i + 1]
    y1, y2 = difference[i], difference[i + 1]

    vm = x1 - y1 * (x2 - x1) / (y2 - y1)

    print("INTERPOLATED CMOS SWITCHING THRESHOLD")
    print("-------------------------------------")
    print(f"Switching threshold (VM): {vm:.6f} V")
    print(f"Half supply voltage:       {5/2:.6f} V")
    print(f"Difference from VDD/2:     {abs(vm - 2.5):.6f} V")
