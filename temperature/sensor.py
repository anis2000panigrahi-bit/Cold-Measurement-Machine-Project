import random

class TemperatureSensor:

    def __init__(self):
        self.temperature = 20.0

    def read_temperature(self):
        change = random.uniform(-2, 2)
        self.temperature += change

        self.temperature = max(0, min(50, self.temperature))

        return round(self.temperature, 2)