# Student Grade Calculator

A simple Python program that collects a student's name and five exam scores, validates the input, calculates the average, and determines the student's performance category.

## Features

- Collects the student's name.
- Accepts five exam scores.
- Converts input scores into integers.
- Validates that exactly five scores are provided.
- Checks that scores are between 0 and 100.
- Handles invalid numerical input using `try/except`.
- Calculates the average score.
- Classifies student performance.

## Grading System

| Average Score | Result |
|---|---|
| 90–100 | Excellent |
| 75–89 | Very Good |
| 50–74 | Pass |
| Below 50 | Fail |

## Requirements

- Python 3.x

No external libraries are required.

## How to Run

1. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate to the project directory:

   ```bash
   cd student-grade-calculator
   ```

3. Run the program:

   ```bash
   python main.py
   ```

## Example

```text
Enter your name: Alex
Enter your scores (separated by spaces): 90 85 80 95 100

Name: Alex
Average: 90.0
Result: Excellent
```

## Concepts Practiced

- Python variables and user input
- Lists and string manipulation
- List comprehensions
- Type conversion
- Conditional statements
- Exception handling
- Generator expressions
- Built-in functions (`sum()`, `len()`, `all()`)


