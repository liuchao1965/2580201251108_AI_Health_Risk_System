import sys
import unittest
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_DIR / "src"
sys.path.insert(0, str(SRC_DIR))

from data_reader import HealthDataReader
from health_record import HealthRecord
from risk_predictor import RiskPredictor
from suggestion_generator import SuggestionGenerator


class HealthSystemTestCase(unittest.TestCase):
    def test_data_reader_loads_sample_data(self):
        data_path = PROJECT_DIR / "data" / "health_data.csv"
        records = HealthDataReader(data_path).read()

        self.assertEqual(len(records), 12)
        self.assertEqual(records[0].name, "张明")
        self.assertEqual(records[0].height_cm, 175)

    def test_bmi_calculation(self):
        record = HealthRecord("T001", "测试", 20, "男", 170, 68, 7, 30, 75, 118, 76)

        self.assertEqual(record.calculate_bmi(), 23.53)

    def test_low_risk_prediction(self):
        record = HealthRecord("T002", "健康样例", 22, "女", 165, 55, 8, 45, 70, 112, 72)
        record.calculate_bmi()
        RiskPredictor().predict(record)

        self.assertEqual(record.risk_level, "低风险")
        self.assertGreaterEqual(record.health_score, 85)

    def test_high_risk_prediction(self):
        record = HealthRecord("T003", "高风险样例", 45, "男", 172, 95, 5, 10, 108, 148, 96)
        record.calculate_bmi()
        RiskPredictor().predict(record)

        self.assertEqual(record.risk_level, "高风险")
        self.assertIn("血压偏高，建议持续监测", record.risk_reasons)

    def test_suggestion_generation(self):
        record = HealthRecord("T004", "建议样例", 35, "男", 170, 86, 5.5, 15, 96, 138, 88)
        record.calculate_bmi()
        RiskPredictor().predict(record)
        SuggestionGenerator().generate(record)

        self.assertTrue(record.suggestions)
        self.assertTrue(any("运动" in suggestion for suggestion in record.suggestions))


if __name__ == "__main__":
    unittest.main()
