import pandas as pd
from .config import CURATED

def export_csv():
    df = pd.read_parquet(CURATED/"tableau_fact_orders.parquet")
    df.to_csv(CURATED/"fact_orders.csv", index=False)

    df2 = pd.read_parquet(CURATED/"tableau_summary_daily.parquet")
    df2.to_csv(CURATED/"summary_daily.csv", index=False)
