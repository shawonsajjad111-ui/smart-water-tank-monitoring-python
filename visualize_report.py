"""Create visual reports for the water tank monitoring project."""

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
IMAGE_DIR = BASE_DIR / "images"
IMAGE_DIR.mkdir(exist_ok=True)

input_path = DATA_DIR / "water_tank_predictions.csv"


def main() -> None:
    if not input_path.exists():
        raise FileNotFoundError("Run monitor_system.py first to create prediction data.")

    df = pd.read_csv(input_path)
    df["timestamp"] = pd.to_datetime(df["timestamp"])

    plt.figure(figsize=(12, 5))
    plt.plot(df["timestamp"], df["water_level_percent"])
    plt.axhline(25, linestyle="--", label="Motor ON Threshold")
    plt.axhline(85, linestyle="--", label="Motor OFF Threshold")
    plt.title("Water Level Trend")
    plt.xlabel("Time")
    plt.ylabel("Water Level (%)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(IMAGE_DIR / "water_level_trend.png", dpi=300)
    plt.close()

    motor_counts = df["motor_decision"].value_counts()
    plt.figure(figsize=(8, 5))
    plt.bar(motor_counts.index, motor_counts.values)
    plt.title("Motor Decision Summary")
    plt.xlabel("Motor Decision")
    plt.ylabel("Count")
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.savefig(IMAGE_DIR / "motor_status_timeline.png", dpi=300)
    plt.close()

    alert_counts = df["alert"].value_counts()
    plt.figure(figsize=(8, 5))
    plt.bar(alert_counts.index, alert_counts.values)
    plt.title("Alert Summary")
    plt.xlabel("Alert Type")
    plt.ylabel("Count")
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.savefig(IMAGE_DIR / "alert_summary.png", dpi=300)
    plt.close()

    print(f"Charts saved to: {IMAGE_DIR}")


if __name__ == "__main__":
    main()
