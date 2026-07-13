import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import IsolationForest
import joblib

# 🔹 Load dataset
data = pd.read_csv("poisoned_dataset.csv")

print("Total samples:", len(data))

# 🔥 Use ONLY normal data (this includes poisoned data)
normal_data = data[data["detected"] == 0]

print("Normal samples used for training:", len(normal_data))

# 🔹 Feature columns
feature_columns = [
    "temperature",
    "humidity",
    "movement",
    "sound_level",
    "battery",
    "fuzz",
    "interval"
]

X = normal_data[feature_columns]

# 🔹 Normalize
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 🔥 Train Isolation Forest
model = IsolationForest(
    n_estimators=100,
    contamination=0.15,   # 🔥 slightly higher → better demo effect
    random_state=42
)

model.fit(X_scaled)

# 🔹 Save model + scaler
joblib.dump(model, "ids_model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("✅ Poisoned IDS model trained successfully!")
