
# Python Day 03 - Conditional Statements

# Program-1. Positive, negative or zero
number = -5
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

# Program-2. Even or odd
number = 7
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

# Program-3. Largest of three numbers
a = 10
b = 25
c = 15
if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)

# Program-4. Voting eligibility
age = 20
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")

# Program-5. Grade calculation
marks = 85
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Needs improvement")

# Program-6. Simple calculator
a = 20
b = 5
operator = "/"
if operator == "+":
    print(a + b)
elif operator == "-":
    print(a - b)
elif operator == "*":
    print(a * b)
elif operator == "/":
    if b != 0:
        print(a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")
