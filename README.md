# 📊 Sales Data Analysis with Python

A data analysis project by [Shakil Khan](https://github.com/holleshakilkhan-bit) — analyzing a fashion store's sales data using **Python, pandas and matplotlib**.

## ✨ What it does

- Loads sales data from CSV (240 orders)
- Calculates total revenue, items sold and average order value
- Finds the best-selling product, category, city and month
- Generates 3 charts: monthly revenue, revenue by category, top 5 products
- Saves a summary report

## 📈 Sample Output

```
Sales Analysis Report
==============================
Total Orders: 240
Total Revenue Bdt: 1333400
Total Items Sold: 734
Average Order Value Bdt: 5555.83
Best Product: Formal Blazer
Best Category: Blazer
Best City: Chattogram
Best Month: October 2026
```

![Monthly Revenue](monthly_revenue.png)

![Top Products](top_products.png)

## 🚀 How to run

```bash
git clone https://github.com/holleshakilkhan-bit/sales-data-analysis.git
cd sales-data-analysis
pip install -r requirements.txt
python analysis.py
```

Charts and the report will be saved in the project folder.

## 📁 Project Structure

```
sales-data-analysis/
├── analysis.py             # Main analysis script
├── requirements.txt        # pandas, matplotlib
├── sales.csv               # Sample sales dataset
├── monthly_revenue.png     # Chart: monthly revenue
├── category_revenue.png    # Chart: revenue by category
├── top_products.png        # Chart: top 5 products
└── report.txt              # Summary report
```

## 🛠️ Tech Stack

- Python
- pandas — data loading, grouping, aggregation
- matplotlib — charts and visualization

---

<p align="center">Made with ❤️ by <a href="https://github.com/holleshakilkhan-bit">Shakil Khan</a> · Jessore, Bangladesh 🇧🇩</p>
