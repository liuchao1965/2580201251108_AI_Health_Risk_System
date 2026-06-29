import csv
from pathlib import Path

from health_record import HealthRecord


class HealthDataReader:
    """Read health records from a CSV file."""

    REQUIRED_COLUMNS = {
        "user_id",
        "name",
        "age",
        "gender",
        "height_cm",
        "weight_kg",
        "sleep_hours",
        "exercise_minutes",
        "resting_heart_rate",
        "systolic_pressure",
        "diastolic_pressure",
    }

    def __init__(self, file_path: str | Path):
        self.file_path = Path(file_path)

    def read(self) -> list[HealthRecord]:
        if not self.file_path.exists():
            raise FileNotFoundError(f"Data file not found: {self.file_path}")

        records: list[HealthRecord] = []
        with self.file_path.open("r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            self._validate_columns(reader.fieldnames or [])
            for row in reader:
                records.append(self._row_to_record(row))
        return records

    def _validate_columns(self, fieldnames: list[str]) -> None:
        missing = self.REQUIRED_COLUMNS - set(fieldnames)
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    def _row_to_record(self, row: dict) -> HealthRecord:
        return HealthRecord(
            user_id=row["user_id"],
            name=row["name"],
            age=int(row["age"]),
            gender=row["gender"],
            height_cm=float(row["height_cm"]),
            weight_kg=float(row["weight_kg"]),
            sleep_hours=float(row["sleep_hours"]),
            exercise_minutes=int(row["exercise_minutes"]),
            resting_heart_rate=int(row["resting_heart_rate"]),
            systolic_pressure=int(row["systolic_pressure"]),
            diastolic_pressure=int(row["diastolic_pressure"]),
        )
