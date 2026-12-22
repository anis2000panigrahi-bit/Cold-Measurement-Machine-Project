# Cold Measurement Machine

## Project Description

The Cold Measurement Machine is a Python-based temperature monitoring application developed using Tkinter.

It simulates temperature readings and displays temperature in Celsius and Fahrenheit. The application identifies whether the temperature is Cold, Normal, or Hot.

## Features

- Live temperature monitoring
- Celsius (°C) measurement
- Fahrenheit (°F) conversion
- Cold, Normal, and Hot temperature detection
- Minimum temperature tracking
- Maximum temperature tracking
- Temperature history saved in CSV format
- Start and Stop monitoring controls
- Graphical User Interface using Tkinter

## Technologies Used

- Python
- Tkinter
- Matplotlib
- CSV
- Random module

## Project Structure

```text
Cold_Measurement_Machine/
│
├── main.py
├── requirements.txt
│
├── temperature/
│   ├── __init__.py
│   ├── sensor.py
│   └── converter.py
│
├── gui/
│   ├── __init__.py
│   └── dashboard.py
│
├── utils/
│   ├── __init__.py
│   └── history.py
│
└── data/
    └── temperature_history.csv
```

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## How to Run

Execute the following command in the terminal:

```bash
python main.py
```

## Temperature Classification

| Temperature | Status |
|---|---|
| Below 15°C | Cold |
| 15°C – 30°C | Normal |
| Above 30°C | Hot |

## Important Note

This project currently uses simulated temperature readings. It does not measure actual environmental temperature using physical hardware.

## Project Developer

**Created by: Anis Kumar Panigrahi**

## License

This project is available for educational and learning purposes.
