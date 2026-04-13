# Healthcare Data Analysis Dashboard

Analyzes 50,000+ patient records to surface trends in outcomes, costs, and readmissions.

## Stack
- **Python** – data cleaning & transformation
- **SQL (SQLite)** – analytical queries
- **Plotly Dash** – interactive dashboard

## Setup

```bash
pip install -r requirements.txt
```

## Run

**Step 1 – Clean the data:**
```bash
python python/data_cleaning.py
```

**Step 2 – Run analysis (optional, prints to terminal):**
```bash
python python/analysis.py
```

**Step 3 – Launch dashboard:**
```bash
python dashboard/dashboard.py
```
Then open http://localhost:8050 in your browser.

## KPIs Tracked
- Total patients & admissions trend
- Average treatment cost by diagnosis and age group
- Patient outcomes (recovered vs deceased)
- Readmission rates by diagnosis
- Average length of stay by department
