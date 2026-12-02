
from database import connect_db

def login():
    email = input("Enter your email: ")
    password = input("Enter your password: ")

    db = connect_db()
    cursor = db.cursor()

    query = """
    SELECT user_id, name
    FROM users
    WHERE email = %s AND password = %s
    """

    cursor.execute(query, (email, password))
    user = cursor.fetchone()
    if user:
    print("Login successful!")
    print("Welcome", user[1])
    print("User ID:", user[0])
    return user[0]
else:
    print("Invalid email or password!")
    return None

    cursor.close()
    db.close()


if __name__ == "__main__":
    login()
