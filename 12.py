# determine wheather the number is a happy number or not

def Happy_number(num):
    seen = set()
    while num != 1 and num not in seen:
        seen.add(num)
        num = sum(int(digit) ** 2 for digit in str(num))
    return num == 1

number = int(input("Enter a number: "))
if Happy_number(number):
    print(number, "is a happy number.")
else:
    print(number, "is not a happy number.")
