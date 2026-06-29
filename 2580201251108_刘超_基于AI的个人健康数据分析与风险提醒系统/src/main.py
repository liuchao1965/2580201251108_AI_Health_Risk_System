from pathlib import Path

from app_controller import AppController


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "health_data.csv"
OUTPUT_DIR = BASE_DIR / "output"


def main() -> None:
    app = AppController(DATA_PATH, OUTPUT_DIR)
    result = app.run()

    print("基于AI的个人健康数据分析与风险提醒系统")
    print("=" * 28)
    print(f"数据总数：{result['summary']['total_records']}")
    print(f"平均BMI：{result['summary']['average_bmi']}")
    print(f"平均健康评分：{result['summary']['average_health_score']}")
    print(f"风险分布：{result['summary']['risk_distribution']}")
    print("")
    print(f"CSV结果：{result['csv_path']}")
    print(f"文本报告：{result['report_path']}")
    print("图表文件：")
    for chart_path in result["chart_paths"]:
        print(f"- {chart_path}")


if __name__ == "__main__":
    main()
