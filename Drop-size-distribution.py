import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------
# LOAD DATA
# ---------------------------
# Option 1: Load from CSV (from your previous code)
df = pd.read_csv("droplet_measurements.csv")

# Use diameter in microns
diameters = df["Diameter_um"].values

# Option 2 (if you already have array)
# diameters = np.array([...])

# Remove zeros / invalid values
diameters = diameters[diameters > 0]

# ---------------------------
# BASIC STATISTICS
# ---------------------------
D10 = np.mean(diameters)
D20 = np.sqrt(np.mean(diameters**2))
D30 = (np.mean(diameters**3))**(1/3)
D32 = np.sum(diameters**3) / np.sum(diameters**2)   # Sauter Mean Diameter
D43 = np.sum(diameters**4) / np.sum(diameters**3)

print(f"D10 (mean): {D10:.2f} µm")
print(f"D30: {D30:.2f} µm")
print(f"D32 (SMD): {D32:.2f} µm")
print(f"D43: {D43:.2f} µm")

# ---------------------------
# HISTOGRAM (NUMBER DISTRIBUTION)
# ---------------------------
plt.figure()
plt.hist(diameters, bins=30)
plt.xlabel("Droplet Diameter (µm)")
plt.ylabel("Count")
plt.title("Number-based Size Distribution")
plt.grid()
plt.savefig("number_distribution.png", dpi=300)
plt.show()

# ---------------------------
# VOLUME DISTRIBUTION
# ---------------------------
# Volume proportional to d^3
volumes = diameters**3

# Create bins
bins = np.linspace(min(diameters), max(diameters), 30)
hist_vol, bin_edges = np.histogram(diameters, bins=bins, weights=volumes)

# Normalize
hist_vol = hist_vol / np.sum(hist_vol)

# Plot
bin_centers = 0.5 * (bin_edges[:-1] + bin_edges[1:])

plt.figure()
plt.bar(bin_centers, hist_vol, width=(bin_edges[1] - bin_edges[0]))
plt.xlabel("Droplet Diameter (µm)")
plt.ylabel("Volume Fraction")
plt.title("Volume-based Size Distribution")
plt.grid()
plt.savefig("volume_distribution.png", dpi=300)
plt.show()

# ---------------------------
# CUMULATIVE DISTRIBUTION
# ---------------------------
sorted_d = np.sort(diameters)
cdf = np.arange(1, len(sorted_d)+1) / len(sorted_d)

plt.figure()
plt.plot(sorted_d, cdf)
plt.xlabel("Droplet Diameter (µm)")
plt.ylabel("Cumulative Fraction")
plt.title("Cumulative Distribution Function (CDF)")
plt.grid()
plt.savefig("cdf.png", dpi=300)
plt.show()
