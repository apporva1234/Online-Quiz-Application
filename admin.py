
from database import connect_db

def admin_login():
    username = input("Enter admin username: ")
    password = input("Enter admin password: ")

    db = connect_db()
    cursor = db.cursor()

    query = """
    SELECT * FROM admins
    WHERE username = %s AND password = %s
    """

    cursor.execute(query, (username, password))
    admin = cursor.fetchone()

    if admin:
        print("\nAdmin Login Successful!")
        print("Welcome Admin!")

        cursor.execute("SELECT * FROM questions")
        questions = cursor.fetchall()

        print("\n--- Quiz Questions ---")

        for q in questions:
            print("\nQuestion ID:", q[0])
            print("Question:", q[1])
            print("A.", q[2])
            print("B.", q[3])
            print("C.", q[4])
            print("D.", q[5])
            print("Correct Answer:", q[6])
    else:
        print("Invalid admin username or password!")

    cursor.close()
    db.close()


if __name__ == "__main__":
    admin_login()
