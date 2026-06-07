# create_db.py
import sqlite3
import bcrypt

conn = sqlite3.connect('database/ztna.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    username TEXT,
    password BLOB,
    role TEXT,
    authorized_devices TEXT,
    allowed_ips TEXT
)
''')

hashed_password = bcrypt.hashpw("admin123".encode('utf-8'), bcrypt.gensalt())

cursor.execute('''
INSERT INTO users (username, password, role, authorized_devices, allowed_ips)
VALUES (?, ?, ?, ?, ?)
''', ('admin', hashed_password, 'admin', 'Mozilla/5.0', '127.0.0.1'))

conn.commit()
conn.close()
print("Database initialized.")
