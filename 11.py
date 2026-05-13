# Function to calculate factorial of a number
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact


# Function to calculate factorial of each digit
def fact_of_digit(num):
    if num == 0:
        print("Factorial of 0 = 1")
        return
    temp = num
    while temp > 0:
        digit = temp % 10
        print("Factorial of", digit, "=", factorial(digit))
        temp = temp // 10


# Function to reverse a number
def reverse_number(num):
    rev = 0
    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num = num // 10
    print("Reversed number =", rev)


# Function to find factors
def factors(num):
    print("Factors of", num, "are:")
    for i in range(1, num + 1):
        if num % i == 0:
            print(i, end=" ")
    print()


# Main program
num = int(input("Enter a number: "))
print("\nMenu:")
print("a. Factorial of each digit")
print("b. Reverse of the number")
print("c. Factors of the number")

choice = input("Enter your choice (a/b/c): ")

if choice == 'a':
    fact_of_digit(num)
elif choice == 'b':
    reverse_number(num)
elif choice == 'c':
    factors(num)
else:
    print("Invalid choice!")