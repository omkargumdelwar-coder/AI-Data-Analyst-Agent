# 🤖 AI Data Analyst Agent

An AI-powered Business Intelligence platform built using Python, Streamlit, Ollama, MySQL, and Power BI.

This project helps users analyze business datasets, generate SQL queries using natural language, identify business losses, discover insights, and create AI-powered business reports using a locally running LLM.

## 🚀 Features

- **Dataset Upload:** Upload CSV and Excel datasets.
- **Data Cleaning:** Handle missing values, duplicate records, and inconsistent data.
- **AI SQL Agent:** Ask business questions in natural language and generate SQL queries.
- **AI Business Insights:** Generate AI-powered business summaries and insights.
- **Loss Analysis:** Identify loss-making products, categories, and cities.
- **AI Recommendations:** Generate suggestions to improve business profitability.
- **Business Reports:** Generate downloadable PDF and TXT reports.
- **Data Quality Analysis:** Analyze missing values, duplicates, and negative values.
- **Power BI Dashboard:** Explore business performance through interactive visualizations.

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
![Recommendations](screenshot/business%20%20recommendation.png)

### 8. Business Report Generator
![Business Report](screenshot/business%20report%20gen.png)

### 9. Data Quality Analyzer
![Data Quality](screenshot/data%20quality%20analyzer.png)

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
├── screenshot/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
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

```bash
pip install -r requirements.txt
```

### 5. Install Ollama and download the AI model

Install Ollama, then run:

```bash
ollama pull llama3.1:8b
```

Make sure the Ollama service is running before using the application.

### 6. Configure MySQL

- Install and start MySQL Server.
- Create a database named `ai_data_analyst`.
- Configure your MySQL username and password.

Set the password in PowerShell:

```powershell
$env:MYSQL_PASSWORD="YOUR_MYSQL_PASSWORD"
```

Replace the placeholder with your own MySQL password. Do not share your password publicly.

### 7. Run the application

```bash
streamlit run app.py
```

The Streamlit application will open in your browser.

## 📊 Power BI Dashboard

The project also includes a manually created Power BI dashboard featuring:

- Total Sales
- Total Profit
- Total Orders
- Total Quantity
- Category-wise Sales
- Monthly Sales Trend
- Top 10 Cities by Sales
- Profit Analysis by Category
- Interactive slicers

Power BI dashboard file: `reports/Superstore_Analytics_Dashboard.pbix`

## 🎯 Project Objective

The objective of this project is to build a local AI-powered data analytics assistant that simplifies business data analysis through Python, SQL, machine learning-based language models, and business intelligence tools.

## 🔮 Future Improvements

- Improve support for different dataset structures.
- Add more advanced AI-driven analytics.
- Improve SQL query validation and security.
- Deploy the application for online access.
- Add more interactive visualizations.

## 👨‍💻 Author

**Omkar Gumdelwar**

B.Tech – Robotics and Artificial Intelligence

GitHub: [omkargumdelwar-coder](https://github.com/omkargumdelwar-coder)

