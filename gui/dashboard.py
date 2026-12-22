import tkinter as tk
from tkinter import ttk
from temperature.sensor import TemperatureSensor
from temperature.converter import celsius_to_fahrenheit
from utils.history import TemperatureHistory


class Dashboard:

    def __init__(self, root):

        self.root = root
        self.root.title("Cold Measurement Machine")
        self.root.geometry("750x550")
        self.root.configure(bg="#17202A")

        self.sensor = TemperatureSensor()
        self.history = TemperatureHistory()

        self.running = False
        self.temperatures = []

        title = tk.Label(
            root,
            text="COLD MEASUREMENT MACHINE",
            font=("Arial", 22, "bold"),
            bg="#17202A",
            fg="white"
        )
        title.pack(pady=25)

        self.celsius_label = tk.Label(
            root,
            text="0 °C",
            font=("Arial", 45, "bold"),
            bg="#17202A",
            fg="#00D4FF"
        )
        self.celsius_label.pack(pady=10)

        self.fahrenheit_label = tk.Label(
            root,
            text="32 °F",
            font=("Arial", 20),
            bg="#17202A",
            fg="white"
        )
        self.fahrenheit_label.pack(pady=5)

        self.status_label = tk.Label(
            root,
            text="Status: Waiting",
            font=("Arial", 18, "bold"),
            bg="#17202A",
            fg="white"
        )
        self.status_label.pack(pady=15)

        self.minimum_label = tk.Label(
            root,
            text="Minimum: -- °C",
            font=("Arial", 12),
            bg="#17202A",
            fg="white"
        )
        self.minimum_label.pack()

        self.maximum_label = tk.Label(
            root,
            text="Maximum: -- °C",
            font=("Arial", 12),
            bg="#17202A",
            fg="white"
        )
        self.maximum_label.pack()

        button_frame = tk.Frame(root, bg="#17202A")
        button_frame.pack(pady=25)

        self.start_button = ttk.Button(
            button_frame,
            text="Start Monitoring",
            command=self.start
        )
        self.start_button.grid(row=0, column=0, padx=10)

        self.stop_button = ttk.Button(
            button_frame,
            text="Stop Monitoring",
            command=self.stop
        )
        self.stop_button.grid(row=0, column=1, padx=10)

        self.update()

    def start(self):
        self.running = True

    def stop(self):
        self.running = False

    def update(self):

        if self.running:

            temperature = self.sensor.read_temperature()

            fahrenheit = celsius_to_fahrenheit(temperature)

            self.celsius_label.config(
                text=f"{temperature} °C"
            )

            self.fahrenheit_label.config(
                text=f"{fahrenheit} °F"
            )

            if temperature < 15:
                status = "COLD"
                color = "#00D4FF"

            elif temperature <= 30:
                status = "NORMAL"
                color = "#2ECC71"

            else:
                status = "HOT"
                color = "#FF5733"

            self.status_label.config(
                text=f"Status: {status}",
                fg=color
            )

            self.temperatures.append(temperature)

            self.minimum_label.config(
                text=f"Minimum: {min(self.temperatures):.2f} °C"
            )

            self.maximum_label.config(
                text=f"Maximum: {max(self.temperatures):.2f} °C"
            )

            self.history.save(temperature)

        self.root.after(2000, self.update)