import pandas as pd
from .config import RAW, INTERIM

def run():
    df = pd.read_csv(RAW/"olist_order_reviews_dataset.csv")
    
    # clean string columns properly
    for c in df.select_dtypes(include="object").columns:
        df[c] = df[c].astype(str).str.strip()
    
    # convert dates
    for c in ["review_creation_date", "review_answer_timestamp"]:
        if c in df:
            df[c] = pd.to_datetime(df[c], errors="coerce", utc=True)
    
    # numeric type
    if "review_score" in df.columns:
        df["review_score"] = pd.to_numeric(df["review_score"], errors="coerce").astype("Int64")
    
    df.to_parquet(INTERIM/"reviews.parquet")
