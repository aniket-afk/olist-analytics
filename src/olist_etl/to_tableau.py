import duckdb
from .config import CURATED

def run():
    con = duckdb.connect((CURATED/"olist.duckdb").as_posix())
    con.execute("COPY (SELECT * FROM summary_daily) TO ? (FORMAT PARQUET);",
                [(CURATED/"tableau_summary_daily.parquet").as_posix()])
    con.execute("COPY (SELECT * FROM v_fact) TO ? (FORMAT PARQUET);",
                [(CURATED/"tableau_fact_orders.parquet").as_posix()])
    con.close()
