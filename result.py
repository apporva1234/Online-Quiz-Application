
from database import connect_db

def view_results():
    db = connect_db()
    cursor = db.cursor()

    query = """
    SELECT results.result_id,
           users.name,
           subjects.subject_name,
           results.score,
           results.total_questions,
           results.quiz_date
    FROM results
    JOIN users
    ON results.user_id = users.user_id
    JOIN subjects
    ON results.subject_id = subjects.subject_id
    """

    cursor.execute(query)
    results = cursor.fetchall()

    print("\n========== QUIZ RESULTS ==========")

    if results:
        for r in results:
            print("\nResult ID:", r[0])
            print("Student Name:", r[1])
            print("Subject:", r[2])
            print("Score:", r[3])
            print("Total Questions:", r[4])
            print("Quiz Date:", r[5])
    else:
        print("No results found!")

    cursor.close()
    db.close()


if __name__ == "__main__":
    view_results()
