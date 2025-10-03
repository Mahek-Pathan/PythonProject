import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Connect
conn = sqlite3.connect("sales_data.db")
cursor = conn.cursor()

# Step 2: Create table
cursor.execute("DROP TABLE IF EXISTS sales")
cursor.execute("""
CREATE TABLE sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    price REAL NOT NULL,
    sale_date DATE
)
""")

# Step 3: Insert  data
data = [
    ('Laptop', 2, 60000, '2025-01-05'),
    ('Headphones', 5, 1500, '2025-01-07'),
    ('Smartphone', 3, 30000, '2025-01-09'),
    ('Laptop', 1, 60000, '2025-01-10'),
    ('Keyboard', 7, 1200, '2025-01-12'),
    ('Smartphone', 2, 28000, '2025-01-15'),
    ('Monitor', 4, 15000, '2025-01-18'),
    ('Mouse', 10, 800, '2025-01-20'),
    ('Headphones', 3, 2000, '2025-01-22'),
    ('Smartwatch', 2, 12000, '2025-01-25'),
    ('Keyboard', 4, 1500, '2025-01-28'),
    ('Monitor', 2, 16000, '2025-01-30')
]

cursor.executemany(
    "INSERT INTO sales (product, quantity, price, sale_date) VALUES (?, ?, ?, ?)",
    data
)
conn.commit()

# Step 4: Query sales summary
query = """
SELECT 
    product, 
    SUM(quantity) AS total_qty, 
    SUM(quantity * price) AS revenue
FROM sales
GROUP BY product
"""
df = pd.read_sql_query(query, conn)

# Step 5: Print results
print("Sales Summary:")
print(df)

# Step 6: Plot bar chart
df.plot(kind='bar', x='product', y='revenue', legend=False)
plt.title("Revenue by Product")
plt.ylabel("Revenue (₹)")
plt.tight_layout()
plt.savefig("sales_chart.png")
plt.show()

# Step 7: Close
conn.close()
