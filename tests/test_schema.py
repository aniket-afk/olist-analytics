import pandas as pd
def test_fact_has_core_columns():
    df = pd.read_parquet("data/curated/fact_orders.parquet")
    for col in ["order_id","order_purchase_timestamp","revenue","freight","order_item_count"]:
        assert col in df.columns
