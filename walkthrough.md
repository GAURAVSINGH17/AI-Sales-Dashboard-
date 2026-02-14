# Project Walkthrough - Interview Demo Script

This guide helps you **run the project** and **explain it** during your interview.

## 1. How to Run
Open your terminal and run:

```bash
# Optional: Generate fresh data
python data_generator.py

# Launch Dashboard
streamlit run app.py
```

## 2. Interview Demo Script
**Scenario:** Screening sharing the dashboard.

**Introduction:**
> "I built this **AI-Powered Sales Report Generator** to solve the problem of manual reporting. Instead of waiting for Excel sheets from 50 stores, this dashboard aggregates everything instantly."

**Feature 1: The Automation (Show Code/Data)**
*Show `data/sales_data.csv` or `sales_analyzer.py`.*
> "I wrote a Python pipeline that mimics real-world ingestion. It cleans raw CSVs, handles missing values, and prepares data for analysis."

**Feature 2: The Dashboard (Show Browser)**
*Scroll through KPIs and Charts.*
> "This gives Area Managers a real-time view. You can see **Total Revenue**, **Orders**, and **Conversion**. I can filter by specific stores (Demonstrate filter to show speed)."

**Feature 3: The "AI" (Show AI Analyst Box)**
*Point to the 'AI Analyst Insights' box.*
> "This is the critical part. My 'AI Analyst' module doesn't just show numbers; it interprets them.
> For example, it automatically flagged **Store X** because it had high footfall but `0` sales. This prompts immediate action."

**Closing:**
> "In a real Lenskart environment, I would connect this to the SQL database, but this prototype demonstrates the full end-to-end value flow."
