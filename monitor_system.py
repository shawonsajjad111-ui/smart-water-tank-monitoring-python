"""Monitor water tank data and apply automation control logic."""

from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
REPORT_DIR = BASE_DIR / "reports"
REPORT_DIR.mkdir(exist_ok=True)

input_path = DATA_DIR / "water_tank_sensor_data.csv"
output_path = DATA_DIR / "water_tank_predictions.csv"
summary_path = REPORT_DIR / "system_summary.txt"


def classify_tank_status(level: float) -> str:
    if level <= 10:
        return "Critical Empty"
    if level <= 25:
        return "Low"
    if level <= 85:
        return "Normal"
    if level <= 95:
        return "Full"
    return "Overflow Risk"


def motor_decision(level: float, current: float) -> str:
    if level <= 25:
        return "MOTOR ON"
    if level >= 85:
        return "MOTOR OFF"
    if current > 6.5 and level < 15:
        return "STOP - DRY RUN RISK"
    return "MONITOR"


def alert_message(level: float, current: float) -> str:
    if level <= 10:
        return "Critical low water level"
    if level > 95:
        return "Overflow risk detected"
    if current > 6.5 and level < 15:
        return "Pump dry-run risk detected"
    return "No alert"


def main() -> None:
    if not input_path.exists():
        raise FileNotFoundError("Run generate_data.py first to create sensor data.")

    df = pd.read_csv(input_path)
    df["tank_status"] = df["water_level_percent"].apply(classify_tank_status)
    df["motor_decision"] = df.apply(
        lambda row: motor_decision(row["water_level_percent"], row["pump_current_amp"]), axis=1
    )
    df["alert"] = df.apply(
        lambda row: alert_message(row["water_level_percent"], row["pump_current_amp"]), axis=1
    )

    df.to_csv(output_path, index=False)

    total_records = len(df)
    alerts = (df["alert"] != "No alert").sum()
    motor_on = (df["motor_decision"] == "MOTOR ON").sum()
    motor_off = (df["motor_decision"] == "MOTOR OFF").sum()
    avg_level = df["water_level_percent"].mean()
    min_level = df["water_level_percent"].min()
    max_level = df["water_level_percent"].max()

    summary = f"""
Smart Water Tank Monitoring System Summary
=========================================

Total Records Analyzed: {total_records}
Average Water Level: {avg_level:.2f}%
Minimum Water Level: {min_level:.2f}%
Maximum Water Level: {max_level:.2f}%
Motor ON Decisions: {motor_on}
Motor OFF Decisions: {motor_off}
Alert Events: {alerts}

Main Automation Rule:
- Turn motor ON when water level is 25% or lower.
- Turn motor OFF when water level is 85% or higher.
- Trigger alerts for critical empty, overflow risk, and dry-run risk.
"""

    summary_path.write_text(summary.strip(), encoding="utf-8")
    print(f"Monitoring complete: {output_path}")
    print(f"Summary report: {summary_path}")


if __name__ == "__main__":
    main()
