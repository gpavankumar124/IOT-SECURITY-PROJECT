import pandas as pd
import random

# 🔹 Load your datasets
data1 = pd.read_csv("training_data.csv")
data2 = pd.read_csv("live_traffic.csv")

# 🔹 Merge both
data = pd.concat([data1, data2], ignore_index=True)

print("Original size:", len(data))

# 🔹 Select attack rows (detected = 1)
attack_data = data[data["detected"] == 1]

# 🔥 Take a portion to poison
poison_fraction = 0.5  # 50% of attacks become "normal"

poison_sample = attack_data.sample(frac=poison_fraction, random_state=42)

# 🔥 Change label → this is poisoning
poison_sample["detected"] = 0

# 🔥 Slightly modify values (make them look normal)
def make_stealth(row):
    row["temperature"] = random.uniform(28, 35)
    row["humidity"] = random.uniform(60, 70)
    row["sound_level"] = random.uniform(40, 50)
    row["battery"] = random.uniform(70, 85)
    return row

poison_sample = poison_sample.apply(make_stealth, axis=1)

# 🔹 Combine back
clean_data = data[data["detected"] == 0]

final_data = pd.concat([clean_data, poison_sample], ignore_index=True)

# 🔹 Shuffle
final_data = final_data.sample(frac=1).reset_index(drop=True)

# 🔹 Save
final_data.to_csv("poisoned_dataset.csv", index=False)

print("✅ Poisoned dataset created!")
print("Final size:", len(final_data))
