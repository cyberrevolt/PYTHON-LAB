# Sum of Even Numbers uisng foor loop

a = int(input("Enter the starting number: "))
b = int(input("Enter the ending number: "))
sum = 0
for i in range(a, b+1):
    if i % 2 == 0:
        sum += i
print("The sum of even number between", a, "and", b, "is", sum)

# sum of odd numbers using while loop

a = int(input("Enter the starting number: "))
b = int(input("Enter the ending number: "))
sum = 0
while a <= b:
    if a % 2 != 0:
        sum += a
print("The sum of odd numbers between", a, "and", b, "is", sum)