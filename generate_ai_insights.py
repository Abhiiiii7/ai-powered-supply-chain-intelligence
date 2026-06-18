import os
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).with_name(".env")
load_dotenv(dotenv_path=env_path)

print("Env exists:", env_path.exists())
print("API Key Loaded:", os.getenv("OPENAI_API_KEY") is not None)
import os
import pandas as pd
import pyodbc
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# OpenAI
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

# SQL Connection
server = os.getenv("SQL_SERVER")
database = os.getenv("SQL_DATABASE")
username = os.getenv("SQL_USERNAME")
password = os.getenv("SQL_PASSWORD")

conn_str = (
    f"DRIVER={{ODBC Driver 18 for SQL Server}};"
    f"SERVER={server};"
    f"DATABASE={database};"
    f"UID={username};"
    f"PWD={password};"
    f"Encrypt=yes;"
    f"TrustServerCertificate=no;"
)

conn = pyodbc.connect(conn_str)

# Read KPI View
kpi = pd.read_sql("SELECT * FROM vw_executive_kpis", conn)

# Read Shipping View
shipping = pd.read_sql(
    """
    SELECT *
    FROM vw_shipping_mode_performance
    """,
    conn
)

# Read Region View
region = pd.read_sql(
    """
    SELECT TOP 10 *
    FROM vw_region_risk
    ORDER BY total_profit DESC
    """,
    conn
)

prompt = f"""
You are a supply chain operations analyst.

Executive KPIs:
{kpi.to_string(index=False)}

Shipping Performance:
{shipping.to_string(index=False)}

Regional Performance:
{region.to_string(index=False)}

Generate:

1. Executive Summary
2. Root Cause Analysis
3. Recommendations

Keep each section concise and business-focused.
"""

response = client.responses.create(
    model="gpt-4o-mini",
    input=prompt
)

ai_text = response.output_text

print(ai_text)

pd.DataFrame(
    {"AI_Insights": [ai_text]}
).to_csv(
    "ai_insights_output.csv",
    index=False,
    encoding="utf-8-sig"
)

print("AI insights saved to ai_insights.csv")