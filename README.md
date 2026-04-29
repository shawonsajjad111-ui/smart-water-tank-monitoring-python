# Smart Water Tank Monitoring and Automation System using Python

I developed this project to connect my Electrical & Electronic Engineering background with Python programming, automation, and IoT-style monitoring. My earlier academic and embedded-system work included an automated water level indicator, so I rebuilt the idea as a Python-based simulation that can be shown clearly on GitHub.

This project simulates water tank sensor data, checks the tank condition, controls the motor decision, detects overflow or dry-run risk, and generates simple reports and charts.

## Why I Built This Project

In real life, water tank monitoring is useful for homes, agriculture, rural infrastructure, telecom sites, and small automation systems. Manual checking can waste time and may cause overflow, pump dry-run, or unnecessary energy use.

Through this project, I wanted to show how Python can be used to model a simple automation system before connecting it with real sensors such as ultrasonic sensors, float switches, Arduino, or Raspberry Pi.

## Project Objectives

- Simulate water level sensor readings
- Classify tank condition as Empty, Low, Medium, Full, or Overflow Risk
- Decide when the motor should be ON, OFF, or in monitoring mode
- Detect abnormal conditions such as overflow risk and dry-run risk
- Save monitoring results in CSV format
- Generate visual charts for easier analysis
- Create a beginner-friendly automation project that connects hardware logic with Python

## Main Features

- Water level data simulation
- Rule-based automation logic
- Motor ON/OFF decision system
- Overflow and dry-run alert detection
- CSV report generation
- Data analysis using Pandas and NumPy
- Visualization using Matplotlib
- Simple project structure for GitHub portfolio use

## Project Structure

```text
smart_water_tank_monitoring_python/
├── data/
│   ├── water_tank_sensor_data.csv
│   └── water_tank_predictions.csv
├── reports/
│   └── system_summary.txt
├── src/
│   ├── generate_data.py
│   ├── monitor_system.py
│   └── visualize_report.py
├── requirements.txt
└── README.md
```

## Tools and Libraries Used

```text
Python
Pandas
NumPy
Matplotlib
CSV file handling
Rule-based automation logic
```

## Installation

First, install the required Python libraries:

```bash
pip install -r requirements.txt
```

## How to Run the Project

### Step 1: Generate sample sensor data

```bash
python src/generate_data.py
```

This creates simulated water level readings and stores them in the `data` folder.

### Step 2: Run the monitoring and automation logic

```bash
python src/monitor_system.py
```

This checks the water level, decides the tank status, controls the motor state, and creates the prediction output file.

### Step 3: Generate charts and summary report

```bash
python src/visualize_report.py
```

This creates visual reports and a system summary for analysis.

## Automation Logic

| Water Level (%) | Tank Condition | Motor Decision |
|---|---|---|
| 0-20 | Empty / Very Low | Motor ON |
| 21-50 | Low | Motor ON |
| 51-85 | Medium | Monitor / Running |
| 86-95 | Full | Motor OFF |
| Above 95 | Overflow Risk | Motor OFF + Alert |

## Example Output Files

After running the project, the system generates:

```text
water_tank_sensor_data.csv
water_tank_predictions.csv
system_summary.txt
water_level_trend.png
motor_status_timeline.png
alert_summary.png
```

## What I Learned from This Project

Through this project, I practiced:

- Writing clean Python scripts
- Simulating sensor-based automation data
- Applying control logic using Python conditions
- Working with CSV files
- Using Pandas for data analysis
- Creating charts with Matplotlib
- Presenting an embedded-system idea as a software project

## Connection with My Background

This project is related to my previous work on microcontroller-based automation and water level indicator systems. It also connects with my interests in smart agriculture, IoT, rural infrastructure, and energy-efficient automation.

Although this version is simulation-based, the same logic can later be connected with real hardware using Arduino, Raspberry Pi, ultrasonic sensors, relay modules, and water pumps.

## Future Improvements

In the future, I plan to improve this project by adding:

- Real-time sensor input from Arduino or Raspberry Pi
- Ultrasonic sensor-based water level measurement
- Automatic relay control for a real water pump
- SMS or email alert system
- Streamlit dashboard
- Solar-powered pump monitoring
- Machine learning-based water usage prediction

## Project Summary

This project shows how I can use Python to convert an embedded automation concept into a data-driven monitoring and control system. It is a small but practical example of applying Python in IoT, automation, and smart infrastructure.
