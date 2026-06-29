from pathlib import Path

from data_reader import HealthDataReader
from health_analyzer import HealthAnalyzer
from result_exporter import ResultExporter
from risk_predictor import RiskPredictor
from suggestion_generator import SuggestionGenerator


class AppController:
    """Coordinate the complete health analysis workflow."""

    def __init__(self, data_path: str | Path, output_dir: str | Path):
        self.reader = HealthDataReader(data_path)
        self.analyzer = HealthAnalyzer()
        self.predictor = RiskPredictor()
        self.suggestion_generator = SuggestionGenerator()
        self.exporter = ResultExporter(output_dir)

    def run(self) -> dict:
        records = self.reader.read()
        self.analyzer.analyze_records(records)
        self.predictor.predict_batch(records)
        self.suggestion_generator.generate_batch(records)
        summary = self.analyzer.build_summary(records)

        csv_path = self.exporter.export_csv(records)
        report_path = self.exporter.export_text_report(records, summary)
        chart_paths = self.exporter.export_charts(records)

        return {
            "records": records,
            "summary": summary,
            "csv_path": csv_path,
            "report_path": report_path,
            "chart_paths": chart_paths,
        }
