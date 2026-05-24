import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/system_activity.csv")

# Convert time column
df['time'] = pd.to_datetime(df['time'])

# Create figure
plt.figure(figsize=(12, 6))

# CPU Graph
plt.plot(df['time'], df['cpu'], label='CPU Usage (%)')

# RAM Graph
plt.plot(df['time'], df['memory'], label='Memory Usage (%)')

# Labels
plt.xlabel("Time")
plt.ylabel("Usage %")

# Title
plt.title("System Activity Monitoring")

# Legend
plt.legend()

# Rotate timestamps
plt.xticks(rotation=45)

# Layout
plt.tight_layout()

# Show graph
plt.show()