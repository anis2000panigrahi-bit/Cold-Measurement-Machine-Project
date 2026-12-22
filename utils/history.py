import csv
import os
from datetime import datetime

class TemperatureHistory:

    def __init__(self):
        os.makedirs("data", exist_ok=True)
        self.file = "data/temperature_history.csv"

        if not os.path.exists(self.file):
            with open(self.file, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Time", "Temperature"])

    def save(self, temperature):
        with open(self.file, "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                datetime.now().strftime("%H:%M:%S"),
                temperature
            ])