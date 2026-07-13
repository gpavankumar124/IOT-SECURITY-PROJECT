import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("data2.csv")

plt.figure()

# 🔹 Detection line
plt.plot(data["detected"], marker='o', label="Detection (0=Normal, 1=Attack)")

# 🔹 Stealth attack region
attack_start = 10
attack_end = 70
plt.axvspan(attack_start, attack_end, alpha=0.2, label="Stealth Attack Phase")

# 🔥 TEMPERATURE (MAKE SLOPE CLEAR)
temp = data["temperature"]

# Normalize (0 to 1)
temp_norm = (temp - temp.min()) / (temp.max() - temp.min())

# 🔥 CONTROL SLOPE HERE
POWER = 1   # 🔥 increase this (2 → 3 → 4 for steeper curve)

temp_amplified = temp_norm ** POWER

# Stretch vertically
temp_amplified = temp_amplified * 1.5

# Shift up slightly
temp_amplified = temp_amplified + 0.05

# Plot
plt.plot(temp_amplified, linestyle='--', linewidth=3, label="Temperature (Amplified)")

# Labels
plt.title("Stealth Attack: Drift vs Detection Failure")
plt.xlabel("Time / Samples")
plt.ylabel("Detection")

plt.legend()
plt.grid()

# Save for PPT
plt.savefig("final_graph.png")

plt.show()
