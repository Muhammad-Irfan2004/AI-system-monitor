import psutil
import pandas as pd
import time
import joblib
from datetime import datetime

model = joblib.load(
    "models/anomaly_model.pkl"
)

print("Real-time IDS started...\n")

while True:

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

    timestamp = datetime.now()

    if prediction[0] == -1:

        print(
            f"[ALERT] Suspicious activity detected at {timestamp}"
        )

    else:

        print(
            f"[NORMAL] System behavior normal at {timestamp}"
        )

    time.sleep(5)