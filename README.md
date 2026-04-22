# Employee-Productivity-Analysis
A robust, end-to-end data analytics project designed to extract actionable insights from workforce performance data. Built with Python, this pipeline processes large-scale employee records (100,000+ rows) to quantify productivity, analyze workflow correlations, and generate automated visual dashboards.
Employee Productivity Analytics Pipeline
A robust, end-to-end data analytics project designed to extract actionable insights from workforce performance data. Built with Python, this pipeline processes large-scale employee records (100,000+ rows) to quantify productivity, analyze workflow correlations, and generate automated visual dashboards.

🚀 Key Features
Feature Engineering: Calculates a custom Productivity_Index (scaled 1-10) based on project throughput relative to total hours worked (regular + overtime).

Exploratory Data Analysis (EDA): Generates multi-variable correlation heatmaps to identify relationships between training hours, tenure, overtime, and overall employee satisfaction.

Automated Visualizations: Programmatically exports high-quality statistical charts using Seaborn and Matplotlib to visualize complex data distributions.

Strategic Reporting: Outputs an executive summary highlighting top-performing departments, burnout risks, and remote work impacts.

🛠️ Tech Stack
Language: Python 3

Data Processing: Pandas

Data Visualization: Matplotlib, Seaborn

Environment: Optimized for Linux/Ubuntu development environments (VS Code / Jupyter Notebooks)

📊 Visual Insights Generated
Running the pipeline automatically generates the following analytical dashboards:

correlation_heatmap.png: A comprehensive matrix mapping the impact of all numerical employee factors.

productivity_by_department.png: A comparative analysis benchmarking cross-departmental performance.

overtime_vs_satisfaction.png: A line progression tracking burnout thresholds and workload limits.

remote_vs_performance.png: A distribution analysis showing the impact of hybrid/remote work frequencies on performance scores.

⚙️ Quick Start Setup
1. Clone the repository

Bash
git clone https://github.com/yourusername/employee-productivity-analysis.git
cd employee-productivity-analysis
2. Set up a virtual environment (Recommended)

Bash
python3 -m venv .venv
source .venv/bin/activate
3. Install dependencies

Bash
pip install pandas matplotlib seaborn
4. Run the analysis
Ensure your dataset (Extended_Employee_Performance_and_Productivity_Data.csv) is placed in the root directory, then execute the script:

Bash
python3 employee_productivity_analysis.py
