# Input
name = input("Enter employee name: ")
basic = float(input("Enter basic monthly salary: "))

# Calculate DA and HRA based on slabs
if basic >= 10000:
    da = 0.40 * basic
    hra = 0.30 * basic
elif basic >= 5000:
    da = 0.40 * basic
    hra = 0.25 * basic
elif basic > 2000:
    da = 0.30 * basic
    hra = 0.20 * basic
else:
    da = 0.30 * basic
    hra = 0.15 * basic

# Total monthly salary
gross_salary = basic + da + hra

# Annual salary
annual_salary = gross_salary * 12

# Income tax calculation
if annual_salary > 50000:
    tax_annual = 0.30 * (annual_salary - 50000)
else:
    tax_annual = 0

# Monthly tax
monthly_tax = tax_annual / 12

# Net monthly salary
net_salary = gross_salary - monthly_tax

# Pay slip
print("\n----- PAY SLIP -----")
print("Name:", name)
print("Basic Salary:", basic)
print("DA:", da)
print("HRA:", hra)
print("Monthly Income Tax:", monthly_tax)
print("Net Monthly Salary:", net_salary)