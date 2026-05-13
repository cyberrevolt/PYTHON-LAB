# print all prime numbers between the given range

a = int(input("Enter the lower limit: "))
b = int(input("Enter the upper limit: "))
print("Prime numbers between", a, "and", b, "are: ")
count = 0
count_two = 0
for i in range(a, b+1):
    if i > 1:
        for j in range(2, i):
            if i % j == 0:
                break
        else:
            print(i)
            count += 1
            if 10 <= i <= 99:
                count_two += 1
print("Total prime numbers between", a, "and", b, "are:", count)
print("Total two digit prime numbers between", a, "and", b, "is: ", count_two)