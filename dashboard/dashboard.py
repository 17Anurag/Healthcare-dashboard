"""
Healthcare Data Analysis Dashboard
Interactive dashboard built with Plotly Dash.
Run: python dashboard/dashboard.py
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, dcc, html, Input, Output
import os
import sys

# Load data (run cleaning first if needed)
DATA_PATH = os.path.join(os.path.dirname(__file__), "../data/cleaned_data.csv")
RAW_PATH = os.path.join(os.path.dirname(__file__), "../data/sample_data.csv")

if os.path.exists(DATA_PATH):
    df = pd.read_csv(DATA_PATH)
else:
    # Fallback: clean on the fly
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../python"))
    from data_cleaning import load_data, clean_data
    df = clean_data(load_data(RAW_PATH))

df["admission_date"] = pd.to_datetime(df["admission_date"])
df["month"] = df["admission_date"].dt.to_period("M").astype(str)

# ── App ──────────────────────────────────────────────────────────────────────
app = Dash(__name__)
app.title = "Healthcare Dashboard"

DIAGNOSES = ["All"] + sorted(df["diagnosis"].unique().tolist())

app.layout = html.Div(style={"fontFamily": "Arial, sans-serif", "padding": "20px", "backgroundColor": "#f4f6f9"}, children=[

    html.H1("Healthcare Data Analysis Dashboard",
            style={"textAlign": "center", "color": "#2c3e50"}),

    # Filter
    html.Div([
        html.Label("Filter by Diagnosis:", style={"fontWeight": "bold"}),
        dcc.Dropdown(id="diagnosis-filter", options=[{"label": d, "value": d} for d in DIAGNOSES],
                     value="All", clearable=False, style={"width": "300px"})
    ], style={"marginBottom": "20px"}),

    # KPI Cards
    html.Div(id="kpi-cards", style={"display": "flex", "gap": "20px", "marginBottom": "30px"}),

    # Row 1
    html.Div([
        dcc.Graph(id="cost-by-diagnosis", style={"flex": 1}),
        dcc.Graph(id="outcome-pie", style={"flex": 1}),
    ], style={"display": "flex", "gap": "20px", "marginBottom": "20px"}),

    # Row 2
    html.Div([
        dcc.Graph(id="admissions-trend", style={"flex": 1}),
        dcc.Graph(id="stay-by-dept", style={"flex": 1}),
    ], style={"display": "flex", "gap": "20px", "marginBottom": "20px"}),

    # Row 3
    html.Div([
        dcc.Graph(id="cost-age-group", style={"flex": 1}),
        dcc.Graph(id="readmission-bar", style={"flex": 1}),
    ], style={"display": "flex", "gap": "20px"}),
])


def filter_df(diagnosis):
    return df if diagnosis == "All" else df[df["diagnosis"] == diagnosis]


def kpi_card(title, value, color):
    return html.Div([
        html.H4(title, style={"margin": "0", "color": "#7f8c8d", "fontSize": "14px"}),
        html.H2(value, style={"margin": "5px 0 0", "color": color})
    ], style={"background": "white", "padding": "20px", "borderRadius": "10px",
              "boxShadow": "0 2px 6px rgba(0,0,0,0.1)", "flex": 1, "textAlign": "center"})


@app.callback(
    Output("kpi-cards", "children"),
    Output("cost-by-diagnosis", "figure"),
    Output("outcome-pie", "figure"),
    Output("admissions-trend", "figure"),
    Output("stay-by-dept", "figure"),
    Output("cost-age-group", "figure"),
    Output("readmission-bar", "figure"),
    Input("diagnosis-filter", "value")
)
def update_dashboard(diagnosis):
    d = filter_df(diagnosis)

    # KPIs
    cards = [
        kpi_card("Total Patients", f"{len(d):,}", "#2980b9"),
        kpi_card("Avg Treatment Cost", f"${d['treatment_cost'].mean():,.0f}", "#27ae60"),
        kpi_card("Avg Stay (days)", f"{d['length_of_stay'].mean():.1f}", "#8e44ad"),
        kpi_card("Readmission Rate", f"{d['readmitted_flag'].mean()*100:.1f}%", "#e74c3c"),
    ]

    # Cost by diagnosis
    cost_fig = px.bar(
        d.groupby("diagnosis")["treatment_cost"].mean().reset_index(),
        x="diagnosis", y="treatment_cost", color="diagnosis",
        title="Avg Treatment Cost by Diagnosis",
        labels={"treatment_cost": "Avg Cost ($)"},
        color_discrete_sequence=px.colors.qualitative.Set2
    )

    # Outcome pie
    outcome_fig = px.pie(
        d, names="outcome", title="Patient Outcomes",
        color_discrete_sequence=["#2ecc71", "#e74c3c", "#f39c12"]
    )

    # Monthly admissions
    trend_fig = px.line(
        d.groupby("month").size().reset_index(name="admissions"),
        x="month", y="admissions", markers=True,
        title="Monthly Admissions Trend"
    )

    # Avg stay by department
    stay_fig = px.bar(
        d.groupby("department")["length_of_stay"].mean().reset_index(),
        x="department", y="length_of_stay", color="department",
        title="Avg Length of Stay by Department",
        labels={"length_of_stay": "Days"},
        color_discrete_sequence=px.colors.qualitative.Pastel
    )

    # Cost by age group
    age_fig = px.bar(
        d.groupby("age_group")["treatment_cost"].mean().reset_index(),
        x="age_group", y="treatment_cost", color="age_group",
        title="Avg Cost by Age Group",
        labels={"treatment_cost": "Avg Cost ($)"},
        color_discrete_sequence=px.colors.qualitative.Bold
    )

    # Readmission rate
    readmit = d.groupby("diagnosis")["readmitted_flag"].mean().mul(100).reset_index()
    readmit.columns = ["diagnosis", "readmission_rate"]
    readmit_fig = px.bar(
        readmit, x="diagnosis", y="readmission_rate", color="diagnosis",
        title="Readmission Rate by Diagnosis (%)",
        labels={"readmission_rate": "Rate (%)"},
        color_discrete_sequence=px.colors.qualitative.Vivid
    )

    return cards, cost_fig, outcome_fig, trend_fig, stay_fig, age_fig, readmit_fig


if __name__ == "__main__":
    app.run(debug=True)
