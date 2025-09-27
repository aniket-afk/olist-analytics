import pandas as pd
from .config import INTERIM

def run():
    g = pd.read_parquet(INTERIM/"geolocation_raw.parquet")
    g["zip5"] = g["geolocation_zip_code_prefix"].astype(str).str.slice(0,5)
    g = (g.dropna(subset=["geolocation_lat","geolocation_lng"])
           .drop_duplicates(["zip5"])
           .rename(columns={"geolocation_lat":"lat","geolocation_lng":"lng"}))
    g[["zip5","lat","lng"]].to_parquet(INTERIM/"geolocation.parquet")
