a = int(input("Enter first angle: "))
b = int(input("Enter second angle: "))
c = int(input("Enter third angle: "))

d = a + b + c

if d == 180:
    print("Triangle is possible.")

    if d == 90:
        print("The triangle is a right triangle.")

    elif d < 90:
        print("The triangle is an acute triangle.")

    else:
        print("The triangle is an obtuse triangle.")

else:
    print("Triangle is not possible.")