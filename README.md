# Sales Data Analysis

An end-to-end sales analysis project using Python and SQL. It loads raw
sales data, cleans it, stores it in a database, and answers key business
questions with queries and charts.

## About the Project

This project analyzes 20 sales orders to uncover trends in revenue,
top products, regional performance, and monthly sales patterns. The goal
is to turn raw data into clear, actionable business insights.

## Tools & Technologies

- **Python** – core scripting and data processing
- **Pandas** – data loading and cleaning
- **SQLite** – lightweight database to store and query data
- **Matplotlib** – charts and visualization

## Project Structure
```
sales-analysis/
│
├── sales.csv # raw sales data
├── analysis.py # main analysis script
├── sales.db # SQLite database (generated)
├── monthly_trend.png # monthly sales line chart
├── top_products.png # top products bar chart
└── README.md
```

## How It Works

1. Load the sales data from `sales.csv` using Pandas.
2. Clean the data (remove missing/invalid rows).
3. Load the cleaned data into a SQLite database.
4. Run SQL queries to answer business questions.
5. Generate charts and save them as PNG files.

## Key Business Questions Answered

- What is the total revenue?
- Which products sell the most?
- Which region performs best?
- How do sales change month to month?
- What is the average order value?

## Key Insights

- **Total Sales:** ₹9,97,000 across 20 orders.
- **Top Products:** Laptop (₹3,85,000) and Phone (₹3,60,000) together
  drive the majority of revenue.
- **Best Region:** North leads with ₹3,07,000 in sales.
- **Monthly Trend:** March was the strongest month (₹1,63,000),
  while April saw a sharp drop (₹49,000).
- **Average Order Value:** ₹49,850 per order.

## Visualizations

**Monthly Sales Trend**

![Monthly Trend](monthly_trend.png)

**Top Products by Revenue**

![Top Products](top_products.png)

## How to Run

1. Make sure Python is installed.
2. Install the required libraries:
```
pip install pandas matplotlib
```

3. Run the script:
```
python analysis.py
```

4. The terminal will display all query results, and two chart images
   (`monthly_trend.png`, `top_products.png`) will be saved in the folder.

## Author

**Khushboo Pandey**
Aspiring Data Analyst