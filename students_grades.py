
name = input("Enter your name: ")

try:
    marks = input("Enter your scores (separated by spaces): ")
    marks_list = [int(mark) for mark in marks.split()]

    if len(marks_list) != 5:
        print("Please enter exactly 5 scores.")

    elif not all(x > 0 and x <= 100 for x in marks_list):
        print("Please enter valid scores between 1 and 100.")

    else:
        average = sum(marks_list) / len(marks_list)

        if average >= 90:
            result = "Excellent"
        elif average >= 75:
            result = "Very Good"
        elif average >= 50:
            result = "Pass"
        else:
            result = "Fail"

        print(f"Name: {name}")
        print(f"Average: {average}")
        print(f"Result: {result}")

except ValueError:
    print("Please enter valid numerical scores.")
