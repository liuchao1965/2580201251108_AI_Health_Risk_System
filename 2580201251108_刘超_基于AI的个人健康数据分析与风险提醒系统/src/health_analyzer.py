from collections import Counter

from health_record import HealthRecord


class HealthAnalyzer:
    """Calculate health indicators and summary statistics."""

    def analyze_records(self, records: list[HealthRecord]) -> list[HealthRecord]:
        for record in records:
            record.calculate_bmi()
        return records

    def build_summary(self, records: list[HealthRecord]) -> dict:
        if not records:
            return {}

        risk_counter = Counter(record.risk_level for record in records)
        avg_bmi = sum(record.bmi for record in records) / len(records)
        avg_score = sum(record.health_score for record in records) / len(records)
        avg_sleep = sum(record.sleep_hours for record in records) / len(records)
        avg_exercise = sum(record.exercise_minutes for record in records) / len(records)

        return {
            "total_records": len(records),
            "average_bmi": round(avg_bmi, 2),
            "average_health_score": round(avg_score, 2),
            "average_sleep_hours": round(avg_sleep, 2),
            "average_exercise_minutes": round(avg_exercise, 2),
            "risk_distribution": dict(risk_counter),
        }
