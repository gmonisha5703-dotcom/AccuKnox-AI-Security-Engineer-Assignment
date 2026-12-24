import csv
import sqlite3

conn = sqlite3.connect('users.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        name TEXT,
        email TEXT
    )
''')

with open('users.csv', 'r', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        cursor.execute(
            'INSERT INTO users (name, email) VALUES (?, ?)',
            (row['name'], row['email'])
        )

conn.commit()

cursor.execute('SELECT * FROM users')
users = cursor.fetchall()
for user in users:
    print(user)

conn.close()
