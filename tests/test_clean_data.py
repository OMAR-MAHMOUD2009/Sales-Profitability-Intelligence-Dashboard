import os
import pandas as pd
from python.clean_data import clean_superstore_data

def test_clean_superstore_creates_files(tmp_path):
    """Simple pytest that verifies clean_superstore_data creates CSV and SQLite files."""
    csv_path = tmp_path / "test.csv"
    df = pd.DataFrame({
        "order_id": [1],
        "order_date": ["2021-01-01"],
        "ship_date": ["2021-01-03"],
        "sales": ["1,000"],
        "profit": [100],
        "discount": [0.0],
        "quantity": [1],
        "shipping_cost": [10],
        "order_priority": ["Medium"],
        "ship_mode": ["Standard Class"],
        "customer_name": ["Test Customer"],
        "segment": ["Consumer"],
        "country": ["United States"],
        "city": ["Test City"],
        "state": ["Test State"],
        "market": ["US"],
        "region": ["North America"],
        "product_id": ["FUR-BO-10001798"],
        "category": ["Furniture"],
        "sub_category": ["Bookcases"],
        "product_name": ["Test Bookcase"],
        "order_year": [2021],
        "order_month": [1],
        "order_quarter": [1],
        "year_month": ["2021-01"]
    })
    df.to_csv(csv_path, index=False)
    out_csv = tmp_path / "out.csv"
    out_db = tmp_path / "out.db"
    clean_superstore_data(str(csv_path), str(out_csv), str(out_db))
    assert out_csv.exists()
    assert out_db.exists()
