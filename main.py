from agents.data_agent import DataAgent
from agents.literature_agent import LiteratureAgent
from agents.analysis_agent import AnalysisAgent
from agents.visualization_agent import VisualizationAgent
from agents.writing_agent import WritingAgent

print("=== AI Research Agent Started ===")

# 1. Fetch Data
data_agent = DataAgent()

df = data_agent.fetch_ecb_data()
df = data_agent.clean_data(df)
df = data_agent.calculate_growth_rate(df)

print(df.head())

# 2. Literature Analysis
literature_agent = LiteratureAgent()

try:
    literature_summary = literature_agent.analyze_literature(
        "data/climate_risk_paper.pdf"
    )
except Exception:
    literature_summary = "No PDF found. Skipping literature analysis."

# 3. Regression Analysis
analysis_agent = AnalysisAgent()

regression_result = analysis_agent.regression_analysis(df)

print(regression_result)

# 4. Visualization
visual_agent = VisualizationAgent()

visual_agent.plot_gdp(df)

# 5. Report Writing
writing_agent = WritingAgent()

report = writing_agent.generate_report(
    literature_summary,
    regression_result
)

with open("reports/final_report.txt", "w", encoding="utf-8") as f:
    f.write(report)

print("=== Report Generated Successfully ===")
