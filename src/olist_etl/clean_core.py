import pandas as pd
from .config import RAW, INTERIM

OBJ_TRIM = lambda df: df.assign(**{c: df[c].astype(str).str.strip()
                                  for c in df.select_dtypes(include="object").columns})

def _dates(df, cols):
    for c in cols:
        if c in df: df[c] = pd.to_datetime(df[c], errors="coerce", utc=True)
    return df

def run():
    customers = pd.read_csv(RAW/"olist_customers_dataset.csv")
    orders    = pd.read_csv(RAW/"olist_orders_dataset.csv")
    items     = pd.read_csv(RAW/"olist_order_items_dataset.csv")
    products  = pd.read_csv(RAW/"olist_products_dataset.csv")
    payments  = pd.read_csv(RAW/"olist_order_payments_dataset.csv")
    sellers   = pd.read_csv(RAW/"olist_sellers_dataset.csv")
    geoloc    = pd.read_csv(RAW/"olist_geolocation_dataset.csv")

    for df in (customers, orders, items, products, payments, sellers, geoloc):
        df[:] = OBJ_TRIM(df)

    orders = _dates(orders, [
        "order_purchase_timestamp","order_approved_at",
        "order_delivered_carrier_date","order_delivered_customer_date",
        "order_estimated_delivery_date"
    ])

    items["price"] = pd.to_numeric(items["price"], errors="coerce")
    items["freight_value"] = pd.to_numeric(items["freight_value"], errors="coerce")
    payments["payment_value"] = pd.to_numeric(payments["payment_value"], errors="coerce")

    customers.drop_duplicates(["customer_id"], inplace=True)
    sellers.drop_duplicates(["seller_id"], inplace=True)
    products.drop_duplicates(["product_id"], inplace=True)
    orders.drop_duplicates(["order_id"], inplace=True)
    items.drop_duplicates(["order_id","order_item_id"], inplace=True)

    customers.to_parquet(INTERIM/"customers.parquet")
    orders.to_parquet(INTERIM/"orders.parquet")
    items.to_parquet(INTERIM/"order_items.parquet")
    products.to_parquet(INTERIM/"products.parquet")
    payments.to_parquet(INTERIM/"payments.parquet")
    sellers.to_parquet(INTERIM/"sellers.parquet")
    geoloc.to_parquet(INTERIM/"geolocation_raw.parquet")
