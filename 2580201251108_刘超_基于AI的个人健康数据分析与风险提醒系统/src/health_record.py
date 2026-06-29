from dataclasses import dataclass, field


@dataclass
class HealthRecord:
    """Single user's health data and derived analysis fields."""

    user_id: str
    name: str
    age: int
    gender: str
    height_cm: float
    weight_kg: float
    sleep_hours: float
    exercise_minutes: int
    resting_heart_rate: int
    systolic_pressure: int
    diastolic_pressure: int
    bmi: float = 0.0
    health_score: int = 0
    risk_level: str = ""
    risk_reasons: list[str] = field(default_factory=list)
    suggestions: list[str] = field(default_factory=list)

    def calculate_bmi(self) -> float:
        height_m = self.height_cm / 100
        if height_m <= 0:
            raise ValueError("Height must be greater than 0.")
        self.bmi = round(self.weight_kg / (height_m * height_m), 2)
        return self.bmi

    def to_result_dict(self) -> dict:
        return {
            "user_id": self.user_id,
            "name": self.name,
            "age": self.age,
            "gender": self.gender,
            "height_cm": self.height_cm,
            "weight_kg": self.weight_kg,
            "bmi": self.bmi,
            "sleep_hours": self.sleep_hours,
            "exercise_minutes": self.exercise_minutes,
            "resting_heart_rate": self.resting_heart_rate,
            "systolic_pressure": self.systolic_pressure,
            "diastolic_pressure": self.diastolic_pressure,
            "health_score": self.health_score,
            "risk_level": self.risk_level,
            "risk_reasons": "；".join(self.risk_reasons),
            "suggestions": "；".join(self.suggestions),
        }
