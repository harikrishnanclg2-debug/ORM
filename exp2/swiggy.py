import sqlite3

# Connect to database
con = sqlite3.connect("canteen.db")
cur = con.cursor()

# Create table
cur.execute("""
CREATE TABLE IF NOT EXISTS FoodOrder (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    food_item TEXT,
    quantity INTEGER,
    price INTEGER,
    is_delivered BOOLEAN
)
""")

# Insert records
orders = [
    ("Arun", "Pizza", 2, 250, 1),
    ("Priya", "Burger", 1, 120, 0),
    ("Karthik", "Sandwich", 3, 180, 1),
    ("Divya", "Pizza", 1, 125, 0),
    ("Sanjay", "French Fries", 2, 160, 0)
]

cur.executemany("""
INSERT INTO FoodOrder
(customer_name, food_item, quantity, price, is_delivered)
VALUES (?, ?, ?, ?, ?)
""", orders)

con.commit()

# Display records
cur.execute("SELECT * FROM FoodOrder")
records = cur.fetchall()

print("FOOD ORDER DETAILS")
print("-" * 75)

for row in records:
    status = "Yes" if row[5] else "No"
    print(row[0], row[1], row[2], row[3],
          row[4], status)

con.close()