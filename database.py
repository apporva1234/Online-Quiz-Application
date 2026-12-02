import mysql.connector

def connect_db():
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="admin",
        database="online_quiz"
    )
    return db
db = connect_db()

if db.is_connected():
    print("MySQL Connected Successfully!")

db.close()