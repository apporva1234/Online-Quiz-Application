
from database import connect_db

def register():
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    password = input("Enter your password: ")

    db = connect_db()
    cursor = db.cursor()

    try:
        query = """
        INSERT INTO users (name, email, password)
        VALUES (%s, %s, %s)
        """
        values = (name, email, password)

        cursor.execute(query, values)
        db.commit()

        print("Registration successful!")

    except Exception as e:
        print("Registration failed:", e)

    finally:
        cursor.close()
        db.close()


if __name__ == "__main__":
    register()
