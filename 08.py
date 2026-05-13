#finding factorial of a number using for loop

n = int(input("Entre a number: "))
fact = 1
for i in range(1, n+1):
    fact *= i
print("Factorial of", n, "is", fact)


# finding factorial of a number using while loop
n = int(input("Entre a number: "))
fact = 1
i = 1
while 1 <= n:
    fact *= i
    i += 1
print("Factorial of", n, "is", fact)