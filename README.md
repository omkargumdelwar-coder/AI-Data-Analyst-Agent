# 🤖 AI Data Analyst Agent

An AI-powered Business Intelligence platform built using Python, Streamlit, Ollama, MySQL and Power BI.

This project helps users analyze business datasets, generate SQL queries using natural language, identify business losses, and create AI-powered business reports.

## 🚀 Features

- **Dataset Upload:** Upload CSV and Excel datasets.
- **Data Cleaning:** Handle missing values, duplicates and inconsistent data.
- **AI SQL Agent:** Ask business questions in natural language and generate SQL queries.
- **AI Business Insights:** Generate summaries and business insights using AI.
- **Loss Analysis:** Identify loss-making products, categories and cities.
- **AI Recommendations:** Generate suggestions to improve profitability.
- **Business Reports:** Generate downloadable PDF and TXT reports.
- **Data Quality Analysis:** Check missing values, duplicates and negative values.
- **Power BI Dashboard:** Interactive business performance dashboard.
![AI Data Analyst Dashboard](dashboard.png)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application interface |
| Ollama | Local AI model execution |
| Llama 3.1 8B | AI-powered analysis |
| MySQL | Database and SQL execution |
| Pandas | Data processing |
| Power BI | Business intelligence dashboard |
| ReportLab | PDF report generation |

## 📂 Project Structure

```text
AI-Data-Analyst-Agent/
│
├── agents/
│   ├── ai_sql_agent.py
│   ├── data_cleaner.py
│   ├── data_fetcher.py
│   ├── data_quality_agent.py
│   ├── insights_agent.py
│   ├── loss_analysis_agent.py
│   ├── recommendation_agent.py
│   └── report_agent.py
│
├── data/
├── database/
├── reports/
├── app.py
├── test_ai.py
├── test_fetcher.py
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/omkargumdelwar-coder/AI-Data-Analyst-Agent.git
cd AI-Data-Analyst-Agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment (Windows)

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

Install the required Python packages used by the project, such as:

```bash
pip install streamlit pandas mysql-connector-python ollama reportlab openpyxl
```

### 5. Install and start Ollama

Install Ollama and download the model:

```bash
ollama pull llama3.1:8b
```

### 6. Configure MySQL

- Install MySQL Server.
- Create a database named `ai_data_analyst`.
- Configure your MySQL credentials using environment variables.

For Windows PowerShell:

```powershell
$

## 📸 Project Screenshots

### 1. Home Dashboard
![Home Dashboard](screenshot/dashboard.png)

### 2. Dataset Upload
![Dataset Upload](screenshot/dataset%20upload.png)

### 3. Data Cleaning Agent
![Data Cleaning](screenshot/data%20cleaning%20agent.png)

### 4. AI SQL Analyst
![SQL Analyst](screenshot/sql%20analyst.png)

### 5. AI Business Insights
![Business Insights](screenshot/business%20insights.png)

### 6. Business Loss Analysis
![Loss Analysis](screenshot/loss%20analysis.png)

### 7. AI Business Recommendations
![Recommendations](screenshot/business%20recommendation.png)

### 8. Business Report Generator
![Business Report](screenshot/business%20report%20gen.png)

### 9. Data Quality Analyzer
![Data Quality](screenshot/data%20quality%20analyzer.png)