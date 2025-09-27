import duckdb
from .config import CURATED

def run():
    con = duckdb.connect((CURATED/"olist.duckdb").as_posix())
    con.execute("INSTALL parquet; LOAD parquet;")
    con.execute(f"CREATE OR REPLACE VIEW v_fact AS SELECT * FROM parquet_scan('{(CURATED/'fact_orders.parquet').as_posix()}');")
    con.execute("""
      CREATE OR REPLACE TABLE summary_daily AS
      SELECT date_trunc('day', order_purchase_timestamp)::date AS dt,
             sum(revenue) AS revenue, sum(freight) AS freight, count(*) AS orders
      FROM v_fact
      GROUP BY 1
      ORDER BY 1;
    """)
    con.close()
