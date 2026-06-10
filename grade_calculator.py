# Student Grade Calculator

def calculate_grade(marks):

    if marks >= 90:
        return "A", "Excellent! Keep shining! 🌟"

    elif marks >= 80:
        return "B", "Very Good! Keep it up! 👍"

    elif marks >= 70:
        return "C", "Good Job! Continue improving. 😊"

    elif marks >= 60:
        return "D", "You can do better. Keep practicing! 📚"

    else:
        return "F", "Don't give up. Work harder and try again! 💪"


name = input("Enter student name: ")

while True:

    try:
        marks = float(input("Enter marks (0-100): "))

        if 0 <= marks <= 100:
            break
        else:
            print("Marks must be between 0 and 100.")

    except ValueError:
        print("Please enter valid numeric marks.")

grade, message = calculate_grade(marks)

print("\n===== RESULT =====")
print(f"Student : {name}")
print(f"Marks   : {marks}")
print(f"Grade   : {grade}")
print(f"Message : {message}")