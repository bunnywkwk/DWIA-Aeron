hours = int(input("Enter number of hours rendered: "))

rate = int(input("Enter rate per hour: "))

premium = int(input("GSIS Premmium: "))

philhealth = int(input("Philhealth:"))

house_loan = int(input("Housing Loan: "))

tax_rate = int(input("Tax rate: "))

tax = tax_rate / 100

gross_salary = hours * rate

total_deduction = gross_salary * tax + philhealth + house_loan  + premium

net_salary = gross_salary - total_deduction 

print("\nGross Salary: ", gross_salary)
print("Total Deduction: ", total_deduction)
print("Net Salary: ", net_salary)