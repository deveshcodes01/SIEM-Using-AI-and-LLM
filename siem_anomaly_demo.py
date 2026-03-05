import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
import numpy as np
with open("My_logs.txt") as f:
    raw_log = f.readlines()

import pandas as pd
df = pd.read_csv("my_logs.csv")
print(df.head())

logs = [
    "2025-03-06 08:00:00, INFO, user login success, user:admin",
    "2025-03-06 08:01:23, INFO,user login success,user:alice",
    "2025-03-06 08:02:45, ERROR, Failed login attempt, user:alice",
    "2025-03-06 08:02:45, INFO,  login success, user:devesh",
    "2025-03-06 08:02:45, ERROR, Failed login attempt, user:rahul",
    "2025-03-06 08:02:45, INFO,  login success, user:rajveer",
    # ...(more log lines)
]

parsed_logs = []
for line in logs:
    parts = [p.strip() for p in line.split(",")]
    timestamp = parts[0]
    level = parts[1]
    message = parts[2]
    user = parts[3].split(":")[1].strip() if "user:" in parts[3] else None
    parsed_logs.append(
        {"timestamp": timestamp, "level": level, "message": message, "user": user})

# Convert to DataFrame for easier analysis
df_logs = pd.DataFrame(parsed_logs)
print(df_logs.head())

# Simulate 50 minutes of normal login attempts counts(around 5 per minutes)
np.random.seed(42)  # for reproducible example
normal_counts = np.random.poisson(lam=5, size=200)

# Simulate anomaly: a spike in login attempts(e.g an attacker tries 30+ times in a minute)
anomalous_counts = np.array([30, 40, 50])

# combine the data
login_attempts = np.concatenate([normal_counts, anomalous_counts])
print("login attempts per minute:", login_attempts)


# prepare the data in the shape the model expects(samples,features)
X = login_attempts.reshape(-1, 1)  # each sample is in a 1-dimensional[count]

# initialize the isolation forest model
model = IsolationForest(contamination=0.05, random_state=42)
# contamination=0.05 means we expect about 5% of the data to be anomalies

# train the model on the data
model.fit(X)

# use the model to predict anomalies
labels = model.predict(X)
# the model outputs +1 for normal points and -1 for anomalies
# extract the anomaly indicies and values

anomaly_indicies = np.where(labels == -1)[0]
anomaly_values = login_attempts[anomaly_indicies]

print("anomaly indicies:", anomaly_indicies)
print("anomaly values(login attempts):", anomaly_values)


plt.plot(login_attempts, label="login attempts per minute")
plt.scatter(anomaly_indicies, anomaly_values, color='red', label="anomalies")
plt.xlabel("time(minute index)")
plt.ylabel("login attempts")
plt.legend()
plt.show()

if len(anomaly_indicies) > 0:
    print(
        f"alert! detected{len(anomaly_indicies)}anomalous events. Initiating response procedures...")
    # Here, you could add code to disable a user or notify an admin, etc.
