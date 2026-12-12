"""A first tour of Python fundamentals.

Run this file with: python Fundamental.py
Read each section, change the examples, and run it again to experiment.
"""


def greet(person):
    return f"Nice to meet you, {person}!"


def main():
    # 1. Values, variables, and basic types
    name = "Maya"          # str: text
    age = 20               # int: whole number
    height = 1.68           # float: decimal number
    is_learning = True      # bool: True or False

    print("Hello,", name)
    print("Age:", age, "| height:", height, "| learning:", is_learning)
    print("The type of age is", type(age).__name__)

    # 2. Operators and formatted strings
    first_number = 17
    second_number = 5
    print("\nArithmetic:")
    print("Addition:", first_number + second_number)
    print("Division:", first_number / second_number)
    print("Whole-number division:", first_number // second_number)
    print("Remainder:", first_number % second_number)
    print(f"{first_number} multiplied by {second_number} is "
          f"{first_number * second_number}.")

    # 3. Decisions: if, elif, and else
    score = 82
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    else:
        grade = "Keep practicing"
    print("\nYour grade:", grade)

    # 4. Repetition: for and while loops
    print("\nCounting with for:")
    for number in range(1, 4):  # range stops before 4
        print(number)

    print("Counting with while:")
    countdown = 3
    while countdown > 0:
        print(countdown)
        countdown -= 1

    # 5. Collections: lists and dictionaries
    fruits = ["apple", "banana", "orange"]
    fruits.append("pear")
    print("\nFirst fruit:", fruits[0])  # List indexes start at 0
    for fruit in fruits:
        print("-", fruit)

    student = {"name": name, "score": score}
    print("Student:", student["name"], "scored", student["score"])

    # 6. Functions: reusable blocks of code
    print("\n" + greet(name))

    # 7. Handling an error
    text = "42"
    try:
        number = int(text)
        print("Converted text to a number:", number)
    except ValueError:
        print("That text cannot be converted to an integer.")


if __name__ == "__main__":
    main()


# Practice ideas:
# 1. Change the name, score, and numbers above.
# 2. Add another grade range using elif.
# 3. Add a favorite food to the fruits list and print it.
# 4. Write a function that takes two numbers and returns their sum.
# 5. Uncomment these lines to ask the user for input:
# user_name = input("What is your name? ")
# print(greet(user_name))