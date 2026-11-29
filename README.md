# ◈ AUDITIQ | AI Audit Intelligence
## 🚀 Live Demo

Try AUDITIQ here:

https://auditiq-ai-intelligence.streamlit.app/

### AI-Powered Financial Audit and Fraud Detection System

AUDITIQ is an end-to-end financial audit and fraud detection project that combines Python, SQL, Excel, Power BI, Streamlit, and Google's Gemini AI to identify suspicious transactions, analyse financial irregularities, and assist auditors in investigations.

The project transforms raw transaction data into meaningful audit insights through automated data cleaning, rule-based fraud risk scoring, interactive visualisation, and an AI-powered audit assistant.

---

## 🎯 Project Objectives

- Automate financial transaction analysis and auditing.
- Identify potentially suspicious transactions using predefined fraud indicators.
- Calculate transaction-level fraud risk scores.
- Analyse suspicious activities across employees, branches, and payment methods.
- Provide interactive financial dashboards.
- Enable natural-language audit investigations using Gemini AI.
- Generate downloadable Excel investigation reports.

## ✨ Key Features

### 1. Data Cleaning and Processing
- Load raw transaction datasets.
- Handle missing and inconsistent values.
- Remove duplicate records.
- Convert and prepare numerical and date columns.
- Generate a structured cleaned dataset using Python and Pandas.

### 2. Fraud Detection and Risk Scoring

AUDITIQ uses three primary fraud indicators:

| Indicator | Detection Rule |
|---|---|
| High Value | Transaction amount greater than ₹100,000 |
| Suspicious Hour | Transaction occurring before 6 AM |
| Large Refund | Refund amount greater than or equal to 80% of transaction amount |

Each triggered indicator contributes one point to the transaction's Fraud Score.

**Risk classification:**
- Score 0: Normal
- Score 1: Review
- Score 2: High Risk
- Score 3: High Risk

Transactions with a Fraud Score of 1 or above are marked for review.

*Note: These are rule-based investigation flags. A suspicious transaction is not necessarily confirmed fraud.*

### 3. Interactive Streamlit Dashboard

- Dark-themed dashboard interface.
- Transaction and audit KPIs.
- Fraud score distribution.
- Audit status visualisation.
- Fraud indicator analysis.
- Employee and branch investigation insights.
- Separate Dashboard and AI Assistant pages.

### 4. Gemini AI Audit Assistant

An AI-powered assistant that allows users to ask audit-related questions in natural language.

Examples:
- Show transactions with Fraud Score 3.
- Which employees have the highest number of suspicious transactions?
- Analyse suspicious transactions by branch.
- Identify high-value transactions.
- Explain the patterns in the audit dataset.

### 5. Excel Investigation Reports

- Generate downloadable audit investigation reports.
- Extract suspicious transactions.
- Identify high-risk transactions.
- Organise investigation findings for further analysis.

### 6. SQL Analysis

- Database schema creation.
- Data cleaning queries.
- Audit investigation queries.
- Fraud analysis queries.

### 7. Power BI Visualisation

An interactive Power BI dashboard provides additional visual analysis of transaction patterns, fraud indicators, and audit findings.

---


## 🖥️ Project Screenshots

### Streamlit Dashboard

![Dashboard Overview](screenshots/dashboard_top.png)

![Dashboard Analytics](screenshots/dashboard_analytics.png)

![Dashboard Investigation Insights](screenshots/dashboard_insights.png)

### AI Audit Assistant

![AI Assistant](screenshots/ai_assistant.png)

### Power BI Dashboard

![Power BI Dashboard](screenshots/powerbi_dashboard.png)


## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and fraud detection |
| Pandas | Data cleaning and analysis |
| MySQL | Database management and SQL analysis |
| Excel | Audit reports and investigation findings |
| Power BI | Business intelligence and visualisation |
| Streamlit | Interactive web application |
| Plotly | Interactive charts |
| Google Gemini AI | AI-powered audit assistant |
| Git & GitHub | Version control and project hosting |

---

## 📊 Dataset Overview

The cleaned dataset contains:

- **50,000 transactions**
- **23 columns**
- Transaction details
- Customer and employee identifiers
- Branch and product information
- Payment methods
- Transaction amounts and refunds
- Fraud indicators and audit classifications

### Dataset Highlights

| Metric | Result |
|---|---:|
| Total Transactions | 50,000 |
| Transactions Marked for Review | 23,913 |
| Normal Transactions | 26,087 |
| High-Risk Transactions (Score ≥ 2) | 4,242 |
| Fraud Score 3 Transactions | 204 |
| Review Transaction Percentage | 47.83% |

These figures represent the current prepared dataset and its rule-based classifications.

---

## 🏗️ Project Structure

```text
audit_fraud_detection/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── .streamlit/
│   └── config.toml
│
├── ai_agent/
│   ├── ai_audit_agent.py
│   ├── audit_engine.py
│   ├── gemini_agent.py
│   └── excel_export.py
│
├── data/
│   ├── raw/
│   ├── cleaned/
│   └── output/
│
├── excel/
├── powerbi/
├── python/
├── reports/
│
└── sql/
    ├── cleaning.sql
    ├── schema.sql
    ├── audit_queries.sql
    └── fraud_queries.sql
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/hassaniprachi/AUDITIQ-AI-Audit-Intelligence.git
cd audit_fraud_detection
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure Gemini API Key

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_gemini_api_key
```

Never upload your `.env` file or expose your API key publicly.

### 4. Run the Application

```bash
streamlit run ai_agent/ai_audit_agent.py
```

The application will open in your browser.

---

## 🔍 Project Workflow

1. Import raw financial transaction data.
2. Clean and preprocess the dataset using Python.
3. Apply fraud detection rules.
4. Calculate transaction-level Fraud Scores.
5. Classify transactions for audit review.
6. Store and analyse data using SQL.
7. Visualise audit insights using Power BI and Streamlit.
8. Investigate transaction patterns using the Gemini AI Assistant.
9. Generate downloadable Excel investigation reports.

---

## 🚀 Future Enhancements

- Machine learning-based fraud prediction.
- Advanced anomaly detection.
- PDF audit report generation.
- Date-wise and branch-wise dashboard filters.
- User authentication and role-based access.
- Automated audit alerts.
- Cloud deployment.

---

## 👩‍💻 Project Information

**Project Name:** AUDITIQ – AI Audit Intelligence  
**Domain:** Financial Analytics | Audit | Fraud Detection | Artificial Intelligence  
**Project Type:** End-to-End Data Analytics and AI Project

---

*AUDITIQ aims to make financial auditing more intelligent, interactive, and data-driven.*