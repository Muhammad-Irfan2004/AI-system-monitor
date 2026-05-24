import psutil
import pandas as pd
import time
from datetime import datetime

data = []

print("Collecting system activity... Press CTRL+C to stop.")

try:
    while True:

        cpu = psutil.cpu_percent()

        memory = psutil.virtual_memory().percent

        processes = len(psutil.pids())

        net = psutil.net_io_counters()

        bytes_sent = net.bytes_sent
        bytes_recv = net.bytes_recv

        timestamp = datetime.now()

        row = {
            "time": timestamp,
            "cpu": cpu,
            "memory": memory,
            "processes": processes,
            "bytes_sent": bytes_sent,
            "bytes_recv": bytes_recv
        }

        data.append(row)

        print(row)

        df = pd.DataFrame(data)

        df.to_csv("data/system_activity.csv", index=False)

        time.sleep(5)

except KeyboardInterrupt:

    print("\nMonitoring stopped.")