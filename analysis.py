#!/usr/bin/env python3
"""
Sales Data Analysis — by Shakil Khan
-------------------------------------
Analyzes a fashion store's sales data with Python (pandas + matplotlib):
total revenue, best-selling products, monthly trend, category and
city-wise sales, and saves charts + a summary report.
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

DATA_PATH = "sales.csv"
OUTPUT_DIR = "."


def load_data(path=DATA_PATH):
    df = pd.read_csv(path, parse_dates=["date"])
    df["revenue"] = df["quantity"] * df["price"]
    return df


def summarize(df):
    summary = {
        "total_orders": len(df),
        "total_revenue_bdt": int(df["revenue"].sum()),
        "total_items_sold": int(df["quantity"].sum()),
        "average_order_value_bdt": round(df["revenue"].mean(), 2),
        "best_product": df.groupby("product")["revenue"].sum().idxmax(),
        "best_category": df.groupby("category")["revenue"].sum().idxmax(),
        "best_city": df.groupby("city")["revenue"].sum().idxmax(),
        "best_month": (
            df.set_index("date")["revenue"].resample("M").sum().idxmax().strftime("%B %Y")
        ),
    }
    return summary


def monthly_revenue(df):
    return df.set_index("date")["revenue"].resample("M").sum()


def save_charts(df):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    monthly = monthly_revenue(df)
    plt.figure(figsize=(10, 5))
    monthly.plot(kind="bar", color="#2563eb")
    plt.title("Monthly Revenue (BDT)")
    plt.xlabel("Month")
    plt.ylabel("Revenue (BDT)")
    plt.xticks(
        range(len(monthly)),
        [d.strftime("%b %Y") for d in monthly.index],
        rotation=30,
        ha="right",
    )
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "monthly_revenue.png"), dpi=150)
    plt.close()

    category = df.groupby("category")["revenue"].sum().sort_values(ascending=False)
    plt.figure(figsize=(8, 5))
    category.plot(kind="pie", autopct="%1.1f%%", startangle=90)
    plt.title("Revenue by Category")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "category_revenue.png"), dpi=150)
    plt.close()

    top_products = df.groupby("product")["revenue"].sum().nlargest(5)
    plt.figure(figsize=(9, 5))
    top_products.plot(kind="barh", color="#d4a017")
    plt.title("Top 5 Products by Revenue (BDT)")
    plt.xlabel("Revenue (BDT)")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "top_products.png"), dpi=150)
    plt.close()


def save_report(summary):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    lines = ["Sales Analysis Report", "=" * 30]
    for key, value in summary.items():
        lines.append(f"{key.replace('_', ' ').title()}: {value}")
    report = "\n".join(lines)
    with open(os.path.join(OUTPUT_DIR, "report.txt"), "w", encoding="utf-8") as f:
        f.write(report + "\n")
    return report


def main():
    df = load_data()
    summary = summarize(df)
    save_charts(df)
    report = save_report(summary)
    print(report)
    print("\nCharts + report saved.")


if __name__ == "__main__":
    main()
