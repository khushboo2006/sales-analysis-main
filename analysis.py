import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

#1 data load 
df = pd.read_csv("sales.csv")

#2 data clean 
df = df.drop_duplicates()
df = df.dropna()
df["Date"]=pd.to_datetime(df["Date"])
df["Total"]=df["Quantity"]*df["UnitPrice"]

print("Rows after cleaning:",len(df))

#3 sqlite database load 

conn = sqlite3.connect("sales.db")
df.to_sql("sales", conn , if_exists="replace", index=False)

#4 SQL queries
 
queries = {
    "Total Sales": "SELECT ROUND(SUM(Total),2) AS total_sales FROM sales;",
    "Top 5 Products":"""
        SELECT Product, SUM(Total) AS revenue
        FROM sales GROUP BY Product
        ORDER BY revenue DESC LIMIT 5;""",
    "Region-wise Sales":"""
        SELECT Region, ROUND(SUM(Total),2) AS revenue
        FROM sales GROUP BY Region ORDER BY revenue DESC;""",
    "Monthly Trend" :"""
        SELECT strftime('%Y-%m',Date)AS month,
            ROUND(SUM(Total),2) AS revenue
        FROM sales GROUP BY month ORDER BY month;""",
    "Average Order Value":"""
        SELECT ROUND (AVG(Total),2) AS avg_order_value FROM sales;"""
}

for name, q in queries.items():
    print(f"\n---{name}---")
    print(pd.read_sql_query(q, conn))


#charts

monthly = pd.read_sql_query(queries["Monthly Trend"], conn)
plt.figure(figsize=(8,4))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="teal")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue(Rs)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_trend.png")
plt.close()

top = pd.read_sql_query(queries["Top 5 Products"],conn)
plt.figure(figsize=(7, 4))
plt.bar(top["Product"], top["revenue"], color="orange")
plt.title("Top 5 Products by Revenue")
plt.xlabel("Product")
plt.ylabel("Revenue (Rs)")
plt.tight_layout()
plt.savefig("top_products.png")
plt.close()

conn.close()
print("\nCharts saved: monthly_trend.png, top_products.png")