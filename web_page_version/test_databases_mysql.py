import sqlite3
conn = sqlite3.connect("DELETE_ME_users.db")
cursor=conn.cursor()
cursor.execute("DROP TABLE users")
cursor.execute("CREATE TABLE IF NOT EXISTS users (name TEXT, age INTEGER, oogly INTEGER)")
cursor.execute("INSERT INTO users VALUES ('Tobias',28,67),('Aimua',368,67)")
conn.commit()

cursor.execute("select * from users WHERE name='Tobias'")
result = cursor.fetchone()
print(f'Result: {result}')

#fetchone leaves result as a tuple. index as such
#fetchall leaves result as a list of tuples. index as such

