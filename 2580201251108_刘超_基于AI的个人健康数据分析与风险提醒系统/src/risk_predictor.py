from health_record import HealthRecord


class RiskPredictor:
    """
    Predict health risk with an interpretable scoring model.

    This project uses a lightweight AI-style rule engine: every health feature
    contributes a weighted score, then the final score is mapped to a risk level.
    The model is transparent and easy to test for an educational project.
    """

    def predict(self, record: HealthRecord) -> HealthRecord:
        score = 100
        reasons: list[str] = []

        score = self._check_bmi(record, score, reasons)
        score = self._check_sleep(record, score, reasons)
        score = self._check_exercise(record, score, reasons)
        score = self._check_heart_rate(record, score, reasons)
        score = self._check_blood_pressure(record, score, reasons)

        record.health_score = max(0, min(100, score))
        record.risk_reasons = reasons or ["当前指标整体较稳定"]
        record.risk_level = self._score_to_level(record.health_score)
        return record

    def predict_batch(self, records: list[HealthRecord]) -> list[HealthRecord]:
        return [self.predict(record) for record in records]

    def _check_bmi(self, record: HealthRecord, score: int, reasons: list[str]) -> int:
        if record.bmi < 18.5:
            reasons.append("BMI偏低，可能存在营养摄入不足风险")
            return score - 12
        if record.bmi < 24:
            return score
        if record.bmi < 28:
            reasons.append("BMI偏高，建议关注体重管理")
            return score - 10
        reasons.append("BMI达到肥胖范围，建议加强饮食和运动管理")
        return score - 20

    def _check_sleep(self, record: HealthRecord, score: int, reasons: list[str]) -> int:
        if record.sleep_hours < 6:
            reasons.append("睡眠时间明显不足")
            return score - 18
        if record.sleep_hours < 7:
            reasons.append("睡眠时间略低于建议水平")
            return score - 8
        if record.sleep_hours > 10:
            reasons.append("睡眠时间偏长，建议关注作息规律")
            return score - 6
        return score

    def _check_exercise(self, record: HealthRecord, score: int, reasons: list[str]) -> int:
        if record.exercise_minutes < 20:
            reasons.append("每日运动时间不足")
            return score - 15
        if record.exercise_minutes < 30:
            reasons.append("运动时间略低，建议逐步增加活动量")
            return score - 6
        return score

    def _check_heart_rate(self, record: HealthRecord, score: int, reasons: list[str]) -> int:
        if record.resting_heart_rate < 55:
            reasons.append("静息心率偏低")
            return score - 8
        if record.resting_heart_rate > 100:
            reasons.append("静息心率偏高")
            return score - 14
        if record.resting_heart_rate > 90:
            reasons.append("静息心率略高")
            return score - 6
        return score

    def _check_blood_pressure(
        self, record: HealthRecord, score: int, reasons: list[str]
    ) -> int:
        if record.systolic_pressure >= 140 or record.diastolic_pressure >= 90:
            reasons.append("血压偏高，建议持续监测")
            return score - 20
        if record.systolic_pressure >= 130 or record.diastolic_pressure >= 85:
            reasons.append("血压接近偏高范围")
            return score - 10
        if record.systolic_pressure < 90 or record.diastolic_pressure < 60:
            reasons.append("血压偏低")
            return score - 8
        return score

    def _score_to_level(self, score: int) -> str:
        if score >= 85:
            return "低风险"
        if score >= 70:
            return "中风险"
        return "高风险"
