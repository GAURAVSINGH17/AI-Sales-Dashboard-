# Technical Implementation Specs

## Project Overview
**Title:** AI-Powered Sales Report Generator
**Goal:** Automate retail sales reporting and anomaly detection.

## Tech Stack
- **Frontend:** Streamlit (Python-based Web Framework)
- **Data Processing:** Pandas, NumPy
- **Visualization:** Plotly Express (Interactive Charts)
- **Logic:** Custom Python Modules (`sales_analyzer`, `ai_insights`)

## Project Structure
```text
Project-2/
├── app.py                # Main Dashboard Application (UI + Layout)
├── sales_analyzer.py     # ETL Engine (Data Loading, Cleaning, KPI Calc)
├── ai_insights.py        # Logic Engine (Anomaly Detection, Pattern Recognition)
├── data_generator.py     # Utility Script (Mock Data Creation)
└── data/                 # Data Storage (CSVs)
```

## Key Modules

### 1. Sales Analyzer (`sales_analyzer.py`)
- **`load_data()`**: Ingests CSV data safely.
- **`clean_data()`**: Implements robust error handling (Missing values = 0).
- **`get_kpis()`**: Aggregates Revenue, Orders, Footfall, AOV.

### 2. AI Analyst (`ai_insights.py`)
- **Rule-Based Engine**: Detects specific operational issues.
- **Triggers**:
    - `Conversion < 2%` (Low Efficiency)
    - `Footfall > 300 & Sales < 10` (Missed Opportunity)
    - `Revenue > Avg + 20%` (High Performance)

### 3. User Interface (`app.py`)
- **Glassmorphism Design**: Modern CSS styling.
- **Dark/Light Mode**: Dynamic theme switching.
- **Responsive Navigation**: Sidebar-driven Page View.
