"""
Healthcare Data Analysis
Runs SQL-style analysis using pandas and sqlite3 on cleaned data.
"""

import pandas as pd
import sqlite3
import os

CLEAN_PATH = os.path.join(os.path.dirname(__file__), "../data/cleaned_data.csv")


def load_to_sqlite(df: pd.DataFrame) -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    df.to_sql("patients", conn, if_exists="replace", index=False)
    return conn


def run_query(conn: sqlite3.Connection, query: str, label: str) -> pd.DataFrame:
    df = pd.read_sql_query(query, conn)
    print(f"\n--- {label} ---")
    print(df.to_string(index=False))
    return df


def analyze(df: pd.DataFrame):
    conn = load_to_sqlite(df)

    run_query(conn, """
        SELECT diagnosis,
               COUNT(*) AS total_patients,
               ROUND(AVG(treatment_cost), 2) AS avg_cost,
               SUM(recovered_flag) AS recovered,
               SUM(CASE WHEN outcome='Deceased' THEN 1 ELSE 0 END) AS deceased
        FROM patients GROUP BY diagnosis ORDER BY total_patients DESC
    """, "Patients by Diagnosis")

    run_query(conn, """
        SELECT department,
               ROUND(AVG(length_of_stay), 1) AS avg_stay_days,
               COUNT(*) AS total_admissions
        FROM patients GROUP BY department ORDER BY avg_stay_days DESC
    """, "Avg Length of Stay by Department")

    run_query(conn, """
        SELECT diagnosis,
               COUNT(*) AS total,
               SUM(readmitted_flag) AS readmissions,
               ROUND(100.0 * SUM(readmitted_flag) / COUNT(*), 2) AS readmission_rate_pct
        FROM patients GROUP BY diagnosis ORDER BY readmission_rate_pct DESC
    """, "Readmission Rate by Diagnosis")

    run_query(conn, """
        SELECT age_group,
               COUNT(*) AS patients,
               ROUND(AVG(treatment_cost), 2) AS avg_cost
        FROM patients GROUP BY age_group ORDER BY avg_cost DESC
    """, "Cost by Age Group")

    conn.close()


if __name__ == "__main__":
    if not os.path.exists(CLEAN_PATH):
        print("Run data_cleaning.py first.")
    else:
        df = pd.read_csv(CLEAN_PATH)
        analyze(df)
