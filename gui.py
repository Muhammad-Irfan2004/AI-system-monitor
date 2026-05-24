import tkinter as tk
import psutil
import pandas as pd
import joblib
from datetime import datetime

# Load trained model
model = joblib.load("models/anomaly_model.pkl")

# Create window
root = tk.Tk()

root.title("Zero-Day IDS Dashboard")
root.geometry("500x400")

# Title
title = tk.Label(
    root,
    text="AI-Based Intrusion Detection System",
    font=("Arial", 16, "bold")
)

title.pack(pady=10)

# Labels
cpu_label = tk.Label(root, text="", font=("Arial", 12))
cpu_label.pack(pady=5)

memory_label = tk.Label(root, text="", font=("Arial", 12))
memory_label.pack(pady=5)

process_label = tk.Label(root, text="", font=("Arial", 12))
process_label.pack(pady=5)

status_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold")
)

status_label.pack(pady=20)

time_label = tk.Label(root, text="", font=("Arial", 10))
time_label.pack(pady=5)


# Update function
def update_dashboard():

    cpu = psutil.cpu_percent()

    memory = psutil.virtual_memory().percent

    processes = len(psutil.pids())

    net = psutil.net_io_counters()

    bytes_sent = net.bytes_sent
    bytes_recv = net.bytes_recv

    sample = pd.DataFrame([{
        "cpu": cpu,
        "memory": memory,
        "processes": processes,
        "bytes_sent": bytes_sent,
        "bytes_recv": bytes_recv
    }])

    prediction = model.predict(sample)

    # Update labels
    cpu_label.config(text=f"CPU Usage: {cpu}%")

    memory_label.config(
        text=f"Memory Usage: {memory}%"
    )

    process_label.config(
        text=f"Running Processes: {processes}"
    )

    current_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    time_label.config(
        text=f"Last Updated: {current_time}"
    )

    # Detection result
    if prediction[0] == -1:

        status_label.config(
            text="ALERT: Suspicious Activity Detected",
            fg="red"
        )

    else:

        status_label.config(
            text="System Normal",
            fg="green"
        )

    # Refresh every 5 seconds
    root.after(5000, update_dashboard)


# Start updates
update_dashboard()

# Run GUI
root.mainloop()