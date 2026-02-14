# 👓 AI-Powered Sales Report Generator

An intelligent sales analytics dashboard built for **Lenskart** that provides real-time operational insights, AI-powered anomaly detection, and comprehensive performance metrics across stores and product categories.

## ✨ Features

- **📊 Interactive Dashboard** - Real-time KPI monitoring with dynamic visualizations
- **🤖 AI-Powered Insights** - Automated anomaly detection and intelligent recommendations
- **📈 Advanced Analytics** - Deep dive into trends, conversions, and revenue patterns
- **🏪 Store Management** - Individual store performance tracking and comparison
- **👓 Product Analytics** - Category-wise performance analysis
- **🎨 Modern UI** - Premium dark theme with glassmorphism effects
- **📱 Responsive Design** - Works seamlessly across different screen sizes

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository**

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Generate sample data**
   ```bash
   python data_generator.py
   ```

4. **Launch the app**
   ```bash
   streamlit run app.py
   ```

### 🎯 **EASY METHOD: Double-Click Launch**

Simply **double-click** the `run_app.bat` file!

This will:
- ✅ Auto-generate data if it doesn't exist
- ✅ Launch the dashboard automatically
- ✅ Open your browser to the app

*No need to use command prompt every time!*

## 📁 Project Structure

```
AI-Powered Sales Report Generator/
├── app.py                  # Main Streamlit application
├── sales_analyzer.py       # Sales data analysis logic
├── ai_insights.py          # AI-powered insight generation
├── data_generator.py       # Sample data generator
├── run_app.bat            # Quick launcher (Windows)
├── requirements.txt       # Python dependencies
├── data/                  # Generated sales data (auto-created)
│   └── sales_data.csv
└── README.md              # This file
```

## 🎨 Dashboard Pages

### 📊 Dashboard
- Overall KPIs (Revenue, Orders, Conversion Rate, AOV)
- AI Analyst Insights with priority alerts
- Revenue trends and category mix
- Store leaderboard

### 📈 Analytics
- Performance trend analysis
- Conversion rate comparisons
- Revenue breakdown by category
- Average Order Value tracking

### 🏪 Stores
- Individual store metrics
- Store-wise revenue trends
- Category breakdown per store
- Comparative store analysis

### 👓 Products
- Category performance metrics
- Revenue and units sold analysis
- Top performing product categories
- Interactive treemap visualization

### 🤖 AI Insights
- Critical alerts and warnings
- Anomaly detection
- Trend identification
- Actionable recommendations

### 📑 Reports
- Professional report generation
- Data export capabilities
- Custom date range selection

## 🔧 Technologies Used

- **Streamlit** - Web application framework
- **Pandas** - Data manipulation and analysis
- **Plotly** - Interactive visualizations
- **NumPy** - Numerical computations

## 📤 How to Upload to GitHub

### Step 1: Create a New Repository

1. Go to [GitHub](https://github.com)
2. Click the **+** icon (top-right) → **New repository**
3. Name it (e.g., `ai-sales-dashboard` or `lenskart-sales-analytics`)
4. Add a description
5. Choose **Public** or **Private**
6. **DO NOT** initialize with README (we already have one!)
7. Click **Create repository**

### Step 2: Upload Your Code

**Option A: Using Git (Recommended)**

```bash
# Navigate to your project folder
cd "c:\Users\user\Desktop\lenscart projects\AI-Powered Sales Report Generator"

# Initialize Git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: AI-Powered Sales Report Generator"

# Add remote (replace YOUR_USERNAME and YOUR_REPO_NAME)
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**Option B: Using GitHub Desktop**

1. Download [GitHub Desktop](https://desktop.github.com/)
2. Install and sign in
3. Click **File** → **Add Local Repository**
4. Select your project folder
5. Click **Publish repository**

**Option C: Upload via Web (Easiest)**

1. On your new GitHub repository page, click **uploading an existing file**
2. Drag and drop all project files (except `data` folder and `__pycache__`)
3. Add commit message: "Initial commit"
4. Click **Commit changes**

### Step 3: Verify Upload

Visit your repository URL to ensure all files are uploaded correctly!

## 📝 Notes

- The `.gitignore` file automatically excludes data files and cache
- Sample data is generated with 30 days of mock sales data
- All visualizations are interactive - hover for details!
- The dashboard auto-refreshes when filters are applied

## 🎓 Interview Tips

When presenting this project:

1. **Explain the Business Value** - How AI insights help operations teams
2. **Highlight Technical Skills** - Python, data visualization, AI/ML concepts
3. **Discuss Scalability** - How this could connect to real databases
4. **Show Problem-Solving** - Why specific metrics matter for retail

## 📧 Contact

Created for **Lenskart AI & Operations Intern Interview**

---

**Made with** ❤️ **and** 🤖 **for Lenskart**
