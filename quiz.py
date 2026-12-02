
from database import connect_db

def start_quiz(user_id):
    db = connect_db()
    cursor = db.cursor()

    # Display subjects
    cursor.execute("SELECT * FROM subjects")
    subjects = cursor.fetchall()

    print("\n--- Available Subjects ---")

    for subject in subjects:
        print(subject[0], "-", subject[1])

    subject_id = int(input("\nEnter Subject ID: "))

    # Get questions
    cursor.execute("SELECT * FROM questions")
    questions = cursor.fetchall()

    score = 0
    total = len(questions)

    print("\n--- Start Your Quiz ---")

    for q in questions:
        print("\n", q[1])
        print("A.", q[2])
        print("B.", q[3])
        print("C.", q[4])
        print("D.", q[5])

        answer = input("Enter your answer: ").strip()

        if answer.lower() == q[6].lower():
            print("Correct Answer!")
            score += 1
        else:
            print("Wrong Answer!")
            print("Correct answer:", q[6])

    print("\n--- Quiz Result ---")
    print("Your Score:", score)
    print("Total Questions:", total)

    # Save result
    query = """
    INSERT INTO results
    (user_id, subject_id, score, total_questions)
    VALUES (%s, %s, %s, %s)
    """

    cursor.execute(query, (user_id, subject_id, score, total))
    db.commit()

    print("Your result saved successfully!")

    cursor.close()
    db.close()


if __name__ == "__main__":
    uid = int(input("Enter your User ID: "))
    start_quiz(uid)
