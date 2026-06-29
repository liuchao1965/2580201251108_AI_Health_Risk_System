from health_record import HealthRecord


class SuggestionGenerator:
    """Generate readable suggestions according to detected risk reasons."""

    KEYWORD_SUGGESTIONS = {
        "BMI偏低": "适当增加优质蛋白和主食摄入，保持规律饮食。",
        "BMI偏高": "控制高糖高油食物摄入，每周保持稳定有氧运动。",
        "肥胖": "建议制定阶段性减重计划，并记录饮食与运动情况。",
        "睡眠": "保持固定入睡时间，减少睡前电子屏幕使用。",
        "运动": "从快走、慢跑或骑行开始，逐步达到每天30分钟以上活动量。",
        "心率": "避免过量咖啡因和熬夜，必要时记录连续一周心率变化。",
        "血压": "减少高盐饮食，保持运动习惯，并定期测量血压。",
    }

    def generate(self, record: HealthRecord) -> HealthRecord:
        suggestions: list[str] = []
        for reason in record.risk_reasons:
            for keyword, suggestion in self.KEYWORD_SUGGESTIONS.items():
                if keyword in reason and suggestion not in suggestions:
                    suggestions.append(suggestion)

        if not suggestions:
            suggestions.append("继续保持当前生活习惯，并定期记录健康数据。")
        if record.risk_level == "高风险":
            suggestions.append("本系统仅作健康提醒，如身体不适请及时咨询专业医生。")

        record.suggestions = suggestions
        return record

    def generate_batch(self, records: list[HealthRecord]) -> list[HealthRecord]:
        return [self.generate(record) for record in records]
