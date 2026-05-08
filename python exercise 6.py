#Task 1
def check_attendance(students, absentees):
    absent_students = []
    for name in students:
        if name in absentees:
          absent_students.append(name)
    return absent_students
  
result = check_attendance(["Alice", "Bob", "Charlie", "David"], ["Bob", "David"])
print(result)

#Task 2
def calculate_average_grade(grades):
    grade_values = grades.values()
    total = sum(grade_values)
    average = total/len(grade_values)
    return average

student_grades = calculate_average_grade({"Alice": 85, "Bob": 92, "Charlie": 78, "David": 90})
print("Average grade:", student_grades)

#Task 3
def operation_selector(operation):
    def add(a, b):
      return a + b
    def multiply(a, b):
      return a * b
    if operation == "add":
      return add
    elif operation == "multiply":
      return multiply


add_func =  operation_selector("add")
add_func(4, 6)
print(add_func(4, 6))
multiply_func = operation_selector("multiply")
multiply_func(3, 7)
print(multiply_func(3, 7))

# Task 4
def calculate_trip_cost(distance, fuel_efficiency, fuel_price):
    total = (distance / fuel_efficiency) * fuel_price
    return total

# Calling the function to test it
trip_cost = calculate_trip_cost(300, 10, 20)
print("Total trip cost:", trip_cost)

grocery_inventory = {
    "Apples": 50,
    "Bananas": 30,
    "Tomatoes": 25,
    "Bread": 15,
    "Milk": 10}

# Updated loop to print both item and quantity
for item, quantity in grocery_inventory.items():
    print(item + ":", quantity)

total_items = sum(grocery_inventory.values())
print("Total items in stock:", total_items)


#Task 5
correct_pin = "1234"
attempts = 0

while attempts < 3:
    pin_number =  input("Enter your PIN: ")
    if pin_number == correct_pin:
        print("Access Granted")
        break
    else:
        print("Access Denied")
        attempts += 1
else:
    print("Account Locked")

#Task 6
import random

scores = [random.randint(0, 100) for _ in range(10)]
print("Scores:", scores)

total_score = 0
for score in scores:
    total_score += score

average_score = total_score / len(scores)
print("Total score:", total_score)
print("Average score:", average_score)

if average_score > 75:
    print("Congratulations! The class average is above 75!")

#Task 7
participants = ["Alice", "Bob", "Charlie", "David", "Eve", "Frank", "Grace", "Heidi", "Ivan", "Judy", "Karl", "Leo", "Mallory", "Nina", "Oscar", "Peggy", "Quinn", "Ruth", "Steve", "Trudy"]

selected_team = random.sample(participants, 5)
print("Selected team members:", selected_team)

#Task 8

import fitness_tracker

walk_dist = float(input("Enter distance walked (km): "))
run_dist = float(input("Enter distance ran (km): "))
cycle_dist = float(input("Enter distance cycled (km): "))

walk_cals = fitness_tracker.walk_calories(walk_dist)
run_cals = fitness_tracker.run_calories(run_dist)
cycle_cals = fitness_tracker.cycle_calories(cycle_dist)

print("Calories burned walking:", walk_cals)
print("Calories burned running:", run_cals)
print("Calories burned cycling:", cycle_cals)

total_cals = walk_cals + run_cals + cycle_cals
print("Total calories burned today:", total_cals)

#Task 10
loan_amount = float(input("Enter the total loan amount: "))
monthly_payment = float(input("Enter your monthly payment amount: "))

while loan_amount > 0:
    if loan_amount < monthly_payment:
        monthly_payment = loan_amount
    loan_amount -= monthly_payment
    print(f"Remaining loan amount: R{loan_amount:.2f}")
print("The loan has been fully paid off!")

