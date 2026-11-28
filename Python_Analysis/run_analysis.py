

from pathlib import Path
import sqlite3
import warnings

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

warnings.filterwarnings("ignore")

# =====================================================
# 1. PROJECT PATHS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "Dataset" / "Raw"
CLEAN_DIR = BASE_DIR / "Dataset" / "Cleaned"
VISUAL_DIR = BASE_DIR / "Visualizations"

CLEAN_DIR.mkdir(parents=True, exist_ok=True)
VISUAL_DIR.mkdir(parents=True, exist_ok=True)

print("\nOLIST E-COMMERCE ANALYSIS STARTED\n")

# =====================================================
# 2. LOAD ALL NINE DATASETS
# =====================================================

files = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "items": "olist_order_items_dataset.csv",
    "products": "olist_products_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "translation": "product_category_name_translation.csv"
}

data = {}

for name, filename in files.items():
    path = RAW_DIR / filename

    if not path.exists():
        raise FileNotFoundError(
            f"Missing {filename}. Put all nine CSV files in Dataset/Raw."
        )

    data[name] = pd.read_csv(path).drop_duplicates()
    print(f"Loaded {filename}: {data[name].shape}")

customers = data["customers"]
orders = data["orders"]
items = data["items"]
products = data["products"]
payments = data["payments"]
reviews = data["reviews"]
sellers = data["sellers"]
geolocation = data["geolocation"]
translation = data["translation"]

# =====================================================
# 3. DATA QUALITY REPORT
# =====================================================

quality = []

for name, df in data.items():
    quality.append({
        "dataset": name,
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum())
    })

pd.DataFrame(quality).to_csv(
    CLEAN_DIR / "data_quality_report.csv", index=False
)

# =====================================================
# 4. CLEAN DATES AND PRODUCT CATEGORIES
# =====================================================

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(orders[col], errors="coerce")

reviews["review_creation_date"] = pd.to_datetime(
    reviews["review_creation_date"], errors="coerce"
)
reviews["review_answer_timestamp"] = pd.to_datetime(
    reviews["review_answer_timestamp"], errors="coerce"
)

products = products.merge(
    translation,
    on="product_category_name",
    how="left"
)

products["product_category_name_english"] = (
    products["product_category_name_english"]
    .fillna(products["product_category_name"])
    .fillna("Unknown")
)

# =====================================================
# 5. DELIVERED ORDERS AND SALES TABLE
# =====================================================

delivered = orders[
    orders["order_status"] == "delivered"
].copy()

sales = items.merge(
    delivered[[
        "order_id",
        "customer_id",
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]],
    on="order_id",
    how="inner"
)

sales = sales.merge(
    products[[
        "product_id",
        "product_category_name_english"
    ]],
    on="product_id",
    how="left"
)

sales["product_category_name_english"] = (
    sales["product_category_name_english"].fillna("Unknown")
)

sales["item_revenue"] = sales["price"].fillna(0)
sales["freight_value"] = sales["freight_value"].fillna(0)

sales["delivery_days"] = (
    sales["order_delivered_customer_date"]
    - sales["order_purchase_timestamp"]
).dt.total_seconds() / 86400

sales["delivery_delay_days"] = (
    sales["order_delivered_customer_date"]
    - sales["order_estimated_delivery_date"]
).dt.total_seconds() / 86400

sales["delivered_late"] = (
    sales["delivery_delay_days"] > 0
).fillna(False)

# =====================================================
# 6. ORDER LEVEL ANALYSIS
# =====================================================

order_level = sales.groupby(
    [
        "order_id",
        "customer_id",
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ],
    as_index=False
).agg(
    item_revenue=("item_revenue", "sum"),
    freight_value=("freight_value", "sum"),
    item_count=("order_item_id", "count"),
    delivery_days=("delivery_days", "first"),
    delivery_delay_days=("delivery_delay_days", "first"),
    delivered_late=("delivered_late", "first")
)

payment_summary = payments.groupby(
    "order_id", as_index=False
).agg(
    payment_value=("payment_value", "sum"),
    payment_installments=("payment_installments", "max")
)

order_level = order_level.merge(
    payment_summary, on="order_id", how="left"
)

order_level = order_level.merge(
    customers[[
        "customer_id",
        "customer_unique_id",
        "customer_state"
    ]],
    on="customer_id",
    how="left"
)

order_level.to_csv(CLEAN_DIR / "order_level.csv", index=False)

# =====================================================
# 7. BUSINESS KPIs
# =====================================================

total_orders = orders["order_id"].nunique()
delivered_count = delivered["order_id"].nunique()
cancelled_count = (orders["order_status"] == "canceled").sum()
total_customers = customers["customer_unique_id"].nunique()
total_revenue = order_level["item_revenue"].sum()

average_order_value = (
    total_revenue / delivered_count if delivered_count else 0
)

late_orders = int(order_level["delivered_late"].sum())

late_percentage = (
    late_orders / delivered_count * 100 if delivered_count else 0
)

average_delivery = order_level["delivery_days"].mean()

kpis = pd.DataFrame([
    ["Total Orders", total_orders],
    ["Delivered Orders", delivered_count],
    ["Cancelled Orders", cancelled_count],
    ["Unique Customers", total_customers],
    ["Delivered Item Revenue", total_revenue],
    ["Average Order Value", average_order_value],
    ["Late Orders", late_orders],
    ["Late Delivery Percentage", late_percentage],
    ["Average Delivery Days", average_delivery]
], columns=["metric", "value"])

kpis.to_csv(CLEAN_DIR / "business_kpis.csv", index=False)

# =====================================================
# 8. MONTHLY SALES
# =====================================================

order_level["month"] = (
    order_level["order_purchase_timestamp"]
    .dt.to_period("M").astype(str)
)

monthly_sales = order_level.groupby(
    "month", as_index=False
).agg(
    revenue=("item_revenue", "sum"),
    orders=("order_id", "nunique"),
    customers=("customer_unique_id", "nunique")
)

monthly_sales.to_csv(
    CLEAN_DIR / "monthly_sales.csv", index=False
)

# =====================================================
# 9. CATEGORY ANALYSIS
# =====================================================

category_sales = sales.groupby(
    "product_category_name_english", as_index=False
).agg(
    revenue=("item_revenue", "sum"),
    units_sold=("order_item_id", "count")
).sort_values("revenue", ascending=False)

category_sales.to_csv(
    CLEAN_DIR / "category_sales.csv", index=False
)

# =====================================================
# 10. PAYMENT ANALYSIS
# =====================================================

payment_analysis = payments.groupby(
    "payment_type", as_index=False
).agg(
    payment_count=("order_id", "count"),
    payment_value=("payment_value", "sum")
)

payment_analysis.to_csv(
    CLEAN_DIR / "payment_analysis.csv", index=False
)

# =====================================================
# 11. CORRECT RFM CUSTOMER SEGMENTATION
# =====================================================

customer_orders = order_level.groupby(
    "customer_unique_id", as_index=False
).agg(
    last_purchase=("order_purchase_timestamp", "max"),
    frequency=("order_id", "nunique"),
    monetary=("item_revenue", "sum")
)

reference_date = (
    order_level["order_purchase_timestamp"].max()
    + pd.Timedelta(days=1)
)

customer_orders["recency"] = (
    reference_date - customer_orders["last_purchase"]
).dt.days

customer_orders["R_score"] = pd.qcut(
    customer_orders["recency"].rank(method="first"),
    5,
    labels=[5, 4, 3, 2, 1]
).astype(int)

customer_orders["F_score"] = pd.qcut(
    customer_orders["frequency"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

customer_orders["M_score"] = pd.qcut(
    customer_orders["monetary"].rank(method="first"),
    5,
    labels=[1, 2, 3, 4, 5]
).astype(int)

customer_orders["RFM_score"] = (
    customer_orders["R_score"].astype(str)
    + customer_orders["F_score"].astype(str)
    + customer_orders["M_score"].astype(str)
)

def assign_segment(row):
    r, f, m = row["R_score"], row["F_score"], row["M_score"]

    if r >= 4 and f >= 4 and m >= 4:
        return "Champions"
    elif f >= 4 and r >= 3:
        return "Loyal Customers"
    elif r >= 4 and f <= 2:
        return "New Customers"
    elif r <= 2 and f >= 3:
        return "At Risk"
    elif r <= 2 and f <= 2:
        return "Hibernating"
    else:
        return "Potential Loyalists"

customer_orders["segment"] = customer_orders.apply(
    assign_segment, axis=1
)

customer_profiles = customers[
    ["customer_unique_id", "customer_state"]
].drop_duplicates("customer_unique_id")

customer_rfm = customer_orders.merge(
    customer_profiles,
    on="customer_unique_id",
    how="left"
)

customer_rfm.to_csv(
    CLEAN_DIR / "customer_rfm.csv", index=False
)

segment_summary = customer_rfm.groupby(
    "segment", as_index=False
).agg(
    customers=("customer_unique_id", "nunique"),
    revenue=("monetary", "sum")
)

segment_summary.to_csv(
    CLEAN_DIR / "customer_segment_summary.csv", index=False
)

# =====================================================
# 12. CORRECT COHORT RETENTION ANALYSIS
# =====================================================

cohort_data = order_level[
    ["customer_unique_id", "order_purchase_timestamp"]
].drop_duplicates().copy()

cohort_data["order_month"] = (
    cohort_data["order_purchase_timestamp"].dt.to_period("M")
)

cohort_data["cohort_month"] = (
    cohort_data.groupby("customer_unique_id")["order_month"]
    .transform("min")
)

cohort_data["cohort_index"] = (
    (cohort_data["order_month"].dt.year
     - cohort_data["cohort_month"].dt.year) * 12
    + cohort_data["order_month"].dt.month
    - cohort_data["cohort_month"].dt.month
    + 1
)

cohort_counts = cohort_data.groupby(
    ["cohort_month", "cohort_index"]
)["customer_unique_id"].nunique().reset_index()

cohort_table = cohort_counts.pivot(
    index="cohort_month",
    columns="cohort_index",
    values="customer_unique_id"
)

retention = cohort_table.divide(
    cohort_table.iloc[:, 0], axis=0
) * 100

retention.index = retention.index.astype(str)
retention.columns = [
    f"Month_{int(c)}" for c in retention.columns
]

retention.to_csv(CLEAN_DIR / "cohort_retention.csv")

# =====================================================
# 13. DELIVERY BY STATE
# =====================================================

delivery_by_state = order_level.groupby(
    "customer_state", as_index=False
).agg(
    orders=("order_id", "nunique"),
    average_delivery_days=("delivery_days", "mean"),
    late_orders=("delivered_late", "sum")
)

delivery_by_state.to_csv(
    CLEAN_DIR / "delivery_by_state.csv", index=False
)

# =====================================================
# 14. SAVE OTHER CLEANED DATASETS
# =====================================================

cleaned_tables = {
    "cleaned_customers.csv": customers,
    "cleaned_orders.csv": orders,
    "cleaned_order_items.csv": items,
    "cleaned_products.csv": products,
    "cleaned_payments.csv": payments,
    "cleaned_reviews.csv": reviews,
    "cleaned_sellers.csv": sellers,
    "cleaned_geolocation.csv": geolocation
}

for filename, df in cleaned_tables.items():
    df.to_csv(CLEAN_DIR / filename, index=False)

# =====================================================
# 15. GENERATE VISUALIZATIONS
# =====================================================

sns.set_theme(style="whitegrid")

plt.figure(figsize=(12, 5))
plt.plot(monthly_sales["month"], monthly_sales["revenue"], marker="o")
plt.title("Monthly Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(VISUAL_DIR / "monthly_revenue.png")
plt.close()

plt.figure(figsize=(12, 5))
plt.plot(monthly_sales["month"], monthly_sales["orders"], marker="o")
plt.title("Monthly Orders")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(VISUAL_DIR / "monthly_orders.png")
plt.close()

top = category_sales.head(10).sort_values("revenue")
plt.figure(figsize=(12, 6))
plt.barh(top["product_category_name_english"], top["revenue"])
plt.title("Top 10 Categories by Revenue")
plt.tight_layout()
plt.savefig(VISUAL_DIR / "top_categories_revenue.png")
plt.close()

top_units = category_sales.nlargest(10, "units_sold").sort_values("units_sold")
plt.figure(figsize=(12, 6))
plt.barh(top_units["product_category_name_english"], top_units["units_sold"])
plt.title("Top 10 Categories by Units Sold")
plt.tight_layout()
plt.savefig(VISUAL_DIR / "top_categories_units.png")
plt.close()

plt.figure(figsize=(8, 5))
plt.bar(payment_analysis["payment_type"], payment_analysis["payment_count"])
plt.title("Payment Method Distribution")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(VISUAL_DIR / "payment_methods.png")
plt.close()

plt.figure(figsize=(8, 5))
plt.hist(reviews["review_score"].dropna(), bins=np.arange(0.5, 6.5, 1))
plt.title("Review Score Distribution")
plt.tight_layout()
plt.savefig(VISUAL_DIR / "review_scores.png")
plt.close()

plt.figure(figsize=(9, 5))
sns.histplot(order_level["delivery_days"].dropna(), bins=30)
plt.title("Delivery Time Distribution")
plt.tight_layout()
plt.savefig(VISUAL_DIR / "delivery_time.png")
plt.close()

plt.figure(figsize=(10, 5))
plt.bar(segment_summary["segment"], segment_summary["customers"])
plt.title("Customer Segments")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(VISUAL_DIR / "customer_segments.png")
plt.close()

plt.figure(figsize=(14, 7))
sns.heatmap(retention, annot=True, fmt=".0f", cmap="Blues")
plt.title("Customer Cohort Retention (%)")
plt.tight_layout()
plt.savefig(VISUAL_DIR / "cohort_retention_heatmap.png")
plt.close()

# =====================================================
# 16. CREATE / REBUILD SQLITE DATABASE
# =====================================================

database_path = BASE_DIR / "olist_analytics.db"

tables = {
    "customers": customers,
    "orders": orders,
    "order_items": items,
    "products": products,
    "payments": payments,
    "order_reviews": reviews,
    "sellers": sellers,
    "order_level": order_level,
    "customer_rfm": customer_rfm,
    "monthly_sales": monthly_sales,
    "category_sales": category_sales,
    "payment_analysis": payment_analysis,
    "customer_segment_summary": segment_summary,
    "cohort_retention": retention.reset_index(),
    "delivery_by_state": delivery_by_state
}

with sqlite3.connect(database_path) as connection:
    for table_name, df in tables.items():
        df.to_sql(
            table_name,
            connection,
            if_exists="replace",
            index=False
        )

# =====================================================
# 17. FINISH
# =====================================================

print("\n" + "=" * 55)
print("PROJECT ANALYSIS COMPLETED SUCCESSFULLY!")
print("=" * 55)

print("\nKey results:")
print(f"Total orders: {total_orders:,}")
print(f"Delivered orders: {delivered_count:,}")
print(f"Unique customers in source: {total_customers:,}")
print(f"Delivered item revenue: {total_revenue:,.2f}")
print(f"Average order value: {average_order_value:,.2f}")
print(f"Late delivery percentage: {late_percentage:.2f}%")

print("\nCleaned files:", CLEAN_DIR)
print("Charts:", VISUAL_DIR)
print("Database:", database_path)
