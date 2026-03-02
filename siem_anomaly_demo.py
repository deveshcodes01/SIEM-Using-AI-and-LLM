with open("My_logs.txt") as f:
    raw_log = f.readlines()

import pandas as pd
df = pd.read_csv("my_logs.csv")
print(df.head())

logs=[
    "2025-03-06 08:00:00, INFO, user login success, user:admin",
    "2025-03-06 08:01:23, INFO,user login success,user:alice",
    "2025-03-06 08:02:45, ERROR, Failed login attempt, user:alice",
    #...(more log lines)
]

parsed_logs = []
for line in logs:
    parts = [p.strip() for p in line.split(",")]
    timestamp = parts[0]
    level = parts[1]
    message = parts[2]
    user = parts[3].split(":")[1].strip() if "user:" in parts[3] else None
    parsed_logs.append({"timestamp":timestamp,"level":level,"message":message,"user":user})

# Convert to DataFrame for easier analysis
df_logs = pd.DataFrame(parsed_logs)
print(df_logs.head())

import numpy as np
#Simulate 50 minutes of normal login attempts counts(around 5 per minutes)
np.random.seed(42) # for reproducible example
normal_counts = np.random.poisson(lam=5,size=50)

