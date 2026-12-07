# CMOS Inverter Characterization and Performance Analysis

## Project Overview

This project investigates the electrical characteristics and performance
of a CMOS inverter using ngspice and Python.

A simplified Level 1 MOSFET model is used to simulate the inverter's
DC voltage transfer characteristic and voltage gain.

## Objectives

- Simulate a CMOS inverter using ngspice.
- Generate the voltage transfer characteristic (VTC).
- Extract the inverter switching threshold.
- Calculate and visualize voltage gain.
- Study the influence of transistor sizing in subsequent experiments.

## Tools Used

- ngspice 45.2
- Python
- NumPy
- Matplotlib
- Linux

## Circuit Parameters

| Parameter | Value |
|---|---:|
| Supply voltage | 5 V |
| Channel length | 1 um |
| NMOS width | 10 um |
| PMOS width | 20 um |
| NMOS threshold voltage | 1 V |
| PMOS threshold voltage | -1 V |
| NMOS KP | 120 uA/V^2 |
| PMOS KP | 50 uA/V^2 |
| Channel-length modulation | 0.03 V^-1 |

## Experiments Completed

### Experiment 01: DC Voltage Transfer Characteristic

- Input voltage sweep: 0 V to 5 V
- Sweep increment: 0.01 V
- Simulation points: 501
- Generated VTC graph.

### Experiment 02: Switching Threshold and Voltage Gain

- Switching threshold estimated using linear interpolation.
- Voltage gain calculated using numerical differentiation.
- VTC and voltage gain graphs generated.

## Simulation Results

| Parameter | Result |
|---|---:|
| Switching threshold | 2.433075 V |
| Maximum voltage gain | - 47.8797 V/V |
| Input voltage at maximum gain | 2.4300 V |

## Repository Structure

- `code/` - Python analysis scripts
- `netlists/` - ngspice circuit netlists
- `simulation/` - Simulation data
- `graphs/` - Generated plots
- `results/` - Extracted results
- `report/` - Project documentation

## Important Note

All results are obtained from a simplified Level 1 MOSFET simulation.
They are simulation-based results, not measurements from fabricated
semiconductor devices. The model does not represent all real-world
short-channel and fabrication effects.

## Future Work

- CMOS inverter transistor sizing analysis.
- Transient response analysis.
- Propagation delay estimation.
- Power consumption analysis.
