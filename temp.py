import sqlite3

conn = sqlite3.connect("dashboard.db")
cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print(cursor.fetchall())

#https://chatgpt.com/share/6949ff77-ec44-8011-9094-0d49230a072e
