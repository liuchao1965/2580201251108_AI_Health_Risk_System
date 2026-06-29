import csv
from pathlib import Path

import matplotlib.pyplot as plt

from health_record import HealthRecord


class ResultExporter:
    """Export analysis results to CSV, text report, and charts."""

    def __init__(self, output_dir: str | Path):
        self.output_dir = Path(output_dir)
        self.chart_dir = self.output_dir / "charts"
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.chart_dir.mkdir(parents=True, exist_ok=True)

    def export_csv(self, records: list[HealthRecord], file_name: str = "health_results.csv") -> Path:
        output_path = self.output_dir / file_name
        rows = [record.to_result_dict() for record in records]
        if not rows:
            return output_path

        with output_path.open("w", encoding="utf-8-sig", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)
        return output_path

    def export_text_report(
        self, records: list[HealthRecord], summary: dict, file_name: str = "health_report.txt"
    ) -> Path:
        output_path = self.output_dir / file_name
        lines = [
            "基于AI的个人健康数据分析与风险提醒系统 - 分析报告",
            "=" * 34,
            "说明：本系统仅用于健康数据辅助分析和风险提醒，不作为医学诊断依据。",
            "",
            f"记录总数：{summary.get('total_records', 0)}",
            f"平均BMI：{summary.get('average_bmi', 0)}",
            f"平均健康评分：{summary.get('average_health_score', 0)}",
            f"平均睡眠时长：{summary.get('average_sleep_hours', 0)}小时",
            f"平均每日运动时长：{summary.get('average_exercise_minutes', 0)}分钟",
            f"风险分布：{summary.get('risk_distribution', {})}",
            "",
            "个人分析结果：",
        ]

        for record in records:
            lines.extend(
                [
                    f"- {record.name}：{record.risk_level}，健康评分{record.health_score}，BMI {record.bmi}",
                    f"  风险原因：{'；'.join(record.risk_reasons)}",
                    f"  建议：{'；'.join(record.suggestions)}",
                ]
            )

        output_path.write_text("\n".join(lines), encoding="utf-8")
        return output_path

    def export_charts(self, records: list[HealthRecord]) -> list[Path]:
        if not records:
            return []

        plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei", "Arial Unicode MS"]
        plt.rcParams["axes.unicode_minus"] = False

        risk_chart = self.chart_dir / "risk_distribution.png"
        bmi_chart = self.chart_dir / "bmi_scores.png"

        risk_counts: dict[str, int] = {}
        for record in records:
            risk_counts[record.risk_level] = risk_counts.get(record.risk_level, 0) + 1

        plt.figure(figsize=(6, 4))
        plt.bar(risk_counts.keys(), risk_counts.values(), color=["#4CAF50", "#FFC107", "#F44336"])
        plt.title("健康风险等级分布")
        plt.xlabel("风险等级")
        plt.ylabel("人数")
        plt.tight_layout()
        plt.savefig(risk_chart, dpi=160)
        plt.close()

        names = [record.name for record in records]
        bmi_values = [record.bmi for record in records]
        scores = [record.health_score for record in records]

        plt.figure(figsize=(9, 4))
        plt.plot(names, bmi_values, marker="o", label="BMI")
        plt.plot(names, scores, marker="s", label="健康评分")
        plt.title("用户BMI与健康评分对比")
        plt.xlabel("用户")
        plt.ylabel("数值")
        plt.legend()
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.savefig(bmi_chart, dpi=160)
        plt.close()

        return [risk_chart, bmi_chart]
