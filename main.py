
from register import register
from login import login
from admin import admin_login
from quiz import start_quiz
from result import view_results

while True:

    print("\n===== ONLINE QUIZ APPLICATION =====")
    print("1. Register")
    print("2. User Login")
    print("3. Admin Login")
    print("4. View Results")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        register()

    elif choice == "2":
        user_id = login()

        if user_id:
            print("\n1. Start Quiz")
            print("2. Back to Main Menu")

            option = input("Enter your choice: ")

            if option == "1":
                start_quiz(user_id)

    elif choice == "3":
        admin_login()

    elif choice == "4":
        view_results()

    elif choice == "5":
        print("Thank you for using Online Quiz Application!")
        break

    else:
        print("Invalid choice! Please try again.")
