# Student Grade Calculator

## Project Overview

The Student Grade Calculator is a Python-based application that calculates a student's grade based on the marks entered by the user. The program validates user input, assigns grades using conditional statements, and displays encouraging messages based on performance.

This project demonstrates the use of functions, loops, conditional statements, and input validation in Python.

---

## Objectives

* Understand decision-making using if-elif-else statements.
* Learn input validation techniques.
* Create reusable functions.
* Implement loops for error handling.
* Build a real-world grading system.

---

## Features

* Accepts student name and marks.
* Validates marks between 0 and 100.
* Handles invalid inputs using a while loop.
* Uses a custom function to calculate grades.
* Displays encouraging messages for each grade.
* Provides a user-friendly output format.

---

## Technologies Used

* Python 3
* Visual Studio Code

---

## Project Structure

```text
Week2_Grade_Calculator/
│
├── grade_calculator.py
├── README.md
├── test_cases.txt
└── screenshots/
    ├── valid_input.png
    └── invalid_input.png
```

---

## Grading Logic

| Marks Range | Grade |
| ----------- | ----- |
| 90 - 100    | A     |
| 80 - 89     | B     |
| 70 - 79     | C     |
| 60 - 69     | D     |
| 0 - 59      | F     |

---

## Program Workflow

1. Ask the user to enter the student name.
2. Ask the user to enter marks.
3. Validate the entered marks.
4. If invalid, prompt the user again.
5. Calculate the grade using a function.
6. Display the final result with an encouraging message.

---

## Function Used

### calculate_grade(marks)

This function accepts the student's marks and returns:

* Grade
* Encouraging Message

Example:

```python
grade, message = calculate_grade(marks)
```

---

## Setup Instructions

### Prerequisites

* Python 3.x installed
* Visual Studio Code installed

### Running the Program

1. Open the project folder in VS Code.
2. Open Terminal.
3. Run the command:

```bash
python grade_calculator.py
```

---

## Sample Output

```text
Enter student name: Himanshu
Enter marks (0-100): 85

===== RESULT =====

Student : Himanshu
Marks   : 85
Grade   : B
Message : Very Good! Keep it up! 👍
```

---

## Input Validation

The program accepts only valid marks between 0 and 100.

Examples of invalid inputs:

```text
120
-10
abc
```

The program will continue asking until valid marks are entered.

---

## Testing Evidence

### Test Case 1

Input:

```text
Name: Himanshu
Marks: 95
```

Expected Output:

```text
Grade: A
Message: Excellent! Keep shining!
```

Result: Passed ✅

---

### Test Case 2

Input:

```text
Name: Himanshu
Marks: 85
```

Expected Output:

```text
Grade: B
Message: Very Good! Keep it up!
```

Result: Passed ✅

---

### Test Case 3

Input:

```text
Marks: 120
```

Expected Output:

```text
Marks must be between 0 and 100.
```

Result: Passed ✅

---

## Screenshots

### Valid Input Example

The program successfully calculates the grade and displays an encouraging message.

![Valid Input Screenshot](screenshots/Screenshot1.png)

---

### Invalid Input Validation

The program detects invalid marks and asks the user to enter a valid value between 0 and 100.

![Invalid Input Screenshot](screenshots/Screenshot2.png)

---

## Learning Outcomes

Through this project, I learned:

* Conditional statements (if-elif-else)
* Functions in Python
* While loops
* Input validation
* Error handling
* Writing structured programs

---

## Conclusion

The Student Grade Calculator successfully meets all project requirements. It demonstrates fundamental programming concepts including decision-making, functions, loops, and validation while providing a practical real-world application.
