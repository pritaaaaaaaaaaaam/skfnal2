
# Imports 
import sqlite3 

# I learned about sqllite3 from SQLite Databases With Python by freeCodeCamp.org . 
#included all the learning materials in the README

# sqlite3.connect("the1database.db") opens a file called " the1database.db " as a database.
# and if that file isnt there yet the  python creates it automatically.
# conn is like a short form for connection and  you have to open it at the start and close it at the end. 
conn = sqlite3.connect("the1database.db")

#as freecodecamp mentions the cursor is the object used to execute commands and fetch results from the database.

#i also found escapeRoomCodings explanation on the sqllite used good and took iam including a few points he mentioned  where he said 
# "A cursor is basically a middleware between your Python code
# and the database. It helps you execute SQL queries and fetch data"
# so basically conn opens the line to the database, but cursor  is the actual thing that writes and reads. 
# Without the cursor you  cannot run any sql commands .

cursor = conn.cursor()

# I learned this CREATE TABLE from escaperoomCoding where i got to know that we use IF NOT EXISTS so the code doesn't crash if the table is
# already there.  meaning if I run the program  second time, it
# wont try to create the table again and cause an error.


# id is integer, primary key , and autoincrement so it's created  automatically when a user adds a new record so user never has to
# type an Id themself the database itself generates it.
# Price is REAL because it is a floating number for obvious reason to perfom calculations 

# i included min_stock as i wanted each product to have its own
# minimum stock level instead of one fixed number for everything . because different product different stock coems in 
cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id        INTEGER PRIMARY KEY AUTOINCREMENT,
        name      TEXT,
        price     REAL,
        quantity  INTEGER,
        min_stock INTEGER
    )
""")

# This sales table I needed somewhere to record every
# sale so I could calculate total revenue and show a sales history.
# product_name tells which product was sold ,  qty_sold  tells  how many units were sold and revenue  is price  * quantity for that sale
cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales (
        id           INTEGER PRIMARY KEY AUTOINCREMENT,
        product_name TEXT,
        qty_sold     INTEGER,
        revenue      REAL
    )
""")


# conn.commit() basically saves everything to the database file on disk.

# Without commit() ,  your changes will only be in the  memory and goesaway
# when the program closes.
conn.commit()