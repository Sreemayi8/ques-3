
import csv
import sqlite3

# Connect to SQLite database
conn = sqlite3.connect("users.db")
cursor = conn.cursor()

# Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
""")

# Read data from CSV file
with open("users.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute("""
        INSERT OR IGNORE INTO users (name, email)
        VALUES (?, ?)
        """, (row["name"], row["email"]))

# Save changes
conn.commit()

# Display stored records
cursor.execute("SELECT * FROM users")

print("User Details:")

for user in cursor.fetchall():
    print(user)

# Close connection
conn.close()

print("CSV data imported successfully!")
