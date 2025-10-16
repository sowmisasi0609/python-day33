print(" 1: Arithmetic Operations ")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(f"Sum: {a + b}")
print(f"Difference: {a - b}")
print(f"Product: {a * b}")
print(f"Quotient: {a / b}")
print(f"Remainder: {a % b}")
print("\n---------------------------------------\n")

print(" 2: Compare Two Numbers")
x = float(input("Enter first number: "))
y = float(input("Enter second number: "))
if x > y:
    print(f"{x} is greater than {y}")
elif x < y:
    print(f"{x} is less than {y}")
else:
    print(f"{x} is equal to {y}")
print("\n---------------------------------------\n")

print("3: Swap Two Numbers")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(f"Before swapping: a = {a}, b = {b}")
a = a + b
b = a - b
a = a - b
print(f"After swapping: a = {a}, b = {b}")
print("\n---------------------------------------\n")

print("4: Check Leap Year")
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a Leap Year")
else:
    print(f"{year} is NOT a Leap Year")
print("\n---------------------------------------\n")
print("5: Largest of Three Numbers")

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
if a >= b and a >= c:
    print(f"The largest number is {a}")
elif b >= a and b >= c:
    print(f"The largest number is {b}")
else:
    print(f"The largest number is {c}")
print("\n---------------------------------------\n")

print("6: Area of a Circle")
radius = float(input("Enter the radius of the circle: "))
area = 3.14 * radius ** 2
print(f"Area of the circle = {area:.2f}")
print("\n---------------------------------------\n")

print(" 7: Positive, Negative, or Zero")
num = float(input("Enter a number: "))
if num > 0:
    print("The number is Positive.")
elif num < 0:
    print("The number is Negative.")
else:
    print("The number is Zero.")
print("\n---------------------------------------\n")

print("8: Voting Eligibility")
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote")
else:
    print("You are NOT eligible to vote")
print("\n---------------------------------------\n")

print("9: Grade Calculator")
marks = int(input("Enter your marks: "))
if marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 60:
    grade = "D"
else:
    grade = "Fail"
print(f"Your grade is: {grade}")

print("10: ATM Withdrawal")
balance = 5000
print(f"Your current balance is ₹{balance}")
withdraw = float(input("Enter amount to withdraw: "))
if withdraw > balance:
    print("Insufficient funds.")
elif withdraw <= 0:
    print("Invalid amount entered.")
else:
    balance -= withdraw
    print(f"Withdrawal successful! Remaining balance: ₹{balance:.2f}")
print("\n---------------------------------------\n")

print("11: Divisibility Check (5 and 11)")
num = int(input("Enter a number: "))
if num % 5 == 0 and num % 11 == 0:
    print(f"{num} is divisible by both 5 and 11.")
else:
    print(f"{num} is NOT divisible by both 5 and 11.")
print("\n---------------------------------------\n")

print("12: Vowel or Consonant")
check = input("Enter a single alphabet: ")
if len(check) != 1 or not check.isalpha():
    print("Please enter only one alphabet character.")
elif check in ('a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'):
    print(f"{check} is a vowel.")
else:
    print(f"{check} is a consonant.")

print("13: Even or Odd")
num = int(input("Enter a number: "))
print("Even" if num % 2 == 0 else "Odd")

