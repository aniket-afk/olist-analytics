import pandas as pd
from .config import INTERIM, CURATED

def run():
    orders = pd.read_parquet(INTERIM/"orders.parquet")
    items  = pd.read_parquet(INTERIM/"order_items.parquet")
    pays   = pd.read_parquet(INTERIM/"payments.parquet")
    cust   = pd.read_parquet(INTERIM/"customers.parquet")
    geo    = pd.read_parquet(INTERIM/"geolocation.parquet")

    agg_items = (items.groupby("order_id", as_index=False)
                      .agg(order_item_count=("order_item_id","count"),
                           revenue=("price","sum"),
                           freight=("freight_value","sum")))
    agg_pay = (pays.groupby("order_id", as_index=False)
                    .agg(total_paid=("payment_value","sum"),
                         payment_methods=("payment_type","nunique")))

    fact = (orders.merge(agg_items, on="order_id", how="left")
                  .merge(agg_pay, on="order_id", how="left")
                  .merge(cust, on="customer_id", how="left"))

    # geocode by zip prefix
    if "customer_zip_code_prefix" in fact.columns:
        fact["zip5"] = fact["customer_zip_code_prefix"].astype(str).str.slice(0,5)
        fact = fact.merge(geo, on="zip5", how="left")

    fact["aov"] = fact["revenue"] / fact["order_item_count"]
    fact["delivery_days_actual"] = (fact["order_delivered_customer_date"] - fact["order_purchase_timestamp"]).dt.days
    fact["delivery_days_est"]    = (fact["order_estimated_delivery_date"] - fact["order_purchase_timestamp"]).dt.days
    fact["late_delivery_flag"]   = (fact["order_delivered_customer_date"] > fact["order_estimated_delivery_date"]).fillna(False)

    fact.to_parquet(CURATED/"fact_orders.parquet")
