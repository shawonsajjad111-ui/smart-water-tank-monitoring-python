"""Generate synthetic water tank sensor data."""

from pathlib import Path
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

np.random.seed(42)

records = 240  # 10 days of hourly data
timestamps = pd.date_range("2026-01-01", periods=records, freq="H")

water_level = []
level = 65

for hour in range(records):
    hour_of_day = timestamps[hour].hour

    # Higher water usage in morning and evening
    if 6 <= hour_of_day <= 9 or 18 <= hour_of_day <= 22:
        consumption = np.random.uniform(4, 9)
    else:
        consumption = np.random.uniform(1, 4)

    # Pump refill event when water level is low
    if level < 30:
        refill = np.random.uniform(15, 30)
    else:
        refill = np.random.uniform(0, 3)

    level = level - consumption + refill + np.random.normal(0, 1.5)
    level = max(0, min(100, level))
    water_level.append(round(level, 2))

flow_rate_lpm = np.random.uniform(8, 28, records).round(2)
pump_current_amp = np.where(np.array(water_level) < 85, np.random.uniform(3, 7, records), np.random.uniform(0, 1, records)).round(2)
sensor_distance_cm = (100 - np.array(water_level)) * 1.5 + np.random.normal(0, 2, records)
sensor_distance_cm = sensor_distance_cm.round(2)

df = pd.DataFrame({
    "timestamp": timestamps,
    "water_level_percent": water_level,
    "flow_rate_lpm": flow_rate_lpm,
    "pump_current_amp": pump_current_amp,
    "sensor_distance_cm": sensor_distance_cm,
})

output_path = DATA_DIR / "water_tank_sensor_data.csv"
df.to_csv(output_path, index=False)
print(f"Generated dataset: {output_path}")
