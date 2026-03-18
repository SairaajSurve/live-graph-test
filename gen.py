import numpy as np
import csv
import time

dt = 0.02
t = 0.0

with open("graph_data.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["graphnum", "time", "value"])

    try:
        while True:
            y1 = np.sin(t)
            y2 = np.cos(t)
            y3 = y1 - y2
            y4 = y1 + y2

            writer.writerow([1, t, y1])
            writer.writerow([2, t, y2])
            writer.writerow([3, t, y3])
            writer.writerow([4, t, y4])

            file.flush()

            t += dt
            time.sleep(dt)

    except KeyboardInterrupt:
        print("\nStreaming stopped.")
