import numpy as np

data = np.loadtxt(
    "simulation/transient/transient_data.dat",
    skiprows=1
)

time = data[:, 0]
vin = data[:, 1]
vout = data[:, 2]


def get_crossings(t, signal, level, direction):
    if direction == "rising":
        indices = np.where(
            (signal[:-1] < level) &
            (signal[1:] >= level)
        )[0]
    else:
        indices = np.where(
            (signal[:-1] > level) &
            (signal[1:] <= level)
        )[0]

    result = []

    for i in indices:
        tc = t[i] + (
            (level - signal[i]) *
            (t[i+1] - t[i]) /
            (signal[i+1] - signal[i])
        )
        result.append(tc)

    return np.array(result)


# Output rise and fall crossings
rise_10 = get_crossings(time, vout, 0.5, "rising")
rise_90 = get_crossings(time, vout, 4.5, "rising")

fall_90 = get_crossings(time, vout, 4.5, "falling")
fall_10 = get_crossings(time, vout, 0.5, "falling")

# Input and output 50% crossings
input_rise = get_crossings(time, vin, 2.5, "rising")
input_fall = get_crossings(time, vin, 2.5, "falling")

output_rise = get_crossings(time, vout, 2.5, "rising")
output_fall = get_crossings(time, vout, 2.5, "falling")


print("\nCMOS INVERTER TIMING ANALYSIS")
print("--------------------------------")

for i, (t10, t90) in enumerate(zip(rise_10, rise_90), 1):
    print(f"Output rise time {i}: {(t90-t10)*1e12:.3f} ps")

for i, (t90, t10) in enumerate(zip(fall_90, fall_10), 1):
    print(f"Output fall time {i}: {(t10-t90)*1e12:.3f} ps")

for i, (tin, tout) in enumerate(zip(input_rise, output_fall), 1):
    print(f"tPHL event {i}: {(tout-tin)*1e12:.3f} ps")

for i, (tin, tout) in enumerate(zip(input_fall, output_rise), 1):
    print(f"tPLH event {i}: {(tout-tin)*1e12:.3f} ps")
