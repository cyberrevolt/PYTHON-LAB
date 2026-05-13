# printing even number using for loop

a = int(input("Enter the starting number: "))
b = int(input("Enter the ending number: "))
for i in range (a, b+1):
    if i % 2 == 0:
        print(i)

# printing even number using while loop
a = int(input("Enter the starting number: "))
b = int(input("Enter the ending number: "))
while a <= b:
    if a % 2 == 0:
        print(a)
    a += 1