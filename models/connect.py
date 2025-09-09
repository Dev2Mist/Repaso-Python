import sqlite3

connection = sqlite3.connect("database/data_db.db")

def conn():
    return connection