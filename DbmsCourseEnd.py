import sqlite3

conn = sqlite3.connect("payroll.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS Employee(
emp_id INTEGER PRIMARY KEY,
name TEXT,
designation TEXT,
basic_salary REAL,
allowance REAL
)
""")

print("----- Payroll Processor with Deductions Calculator -----")

emp_id = input("Enter Employee ID: ")
name = input("Enter Employee Name: ")
designation = input("Enter Designation: ")
basic_salary = float(input("Enter Basic Salary: "))
allowance = float(input("Enter Allowance: "))

cursor.execute("INSERT INTO Employee VALUES(?,?,?,?,?)",
(emp_id,name,designation,basic_salary,allowance))

conn.commit()

gross_salary = basic_salary + allowance
tax_rate = 0.10
pf_rate = 0.05

tax = basic_salary * tax_rate
pf = basic_salary * pf_rate
total_deductions = tax + pf
net_salary = gross_salary - total_deductions

print("\n----- Employee Details -----")
print("Employee ID:", emp_id)
print("Employee Name:", name)
print("Designation:", designation)

print("\n----- Salary Details -----")
print("Basic Salary:", basic_salary)
print("Allowance:", allowance)

print("\n----- Gross Salary -----")
print("Gross Salary:", gross_salary)

print("\n----- Deductions -----")
print("Tax Rate:", tax_rate * 100, "%")
print("PF Rate:", pf_rate * 100, "%")
print("Tax Deduction:", tax)
print("PF Deduction:", pf)

print("\n----- Total Deductions -----")
print("Total Deductions:", total_deductions)

print("\n----- Net Salary -----")
print("Net Salary:", net_salary)

print("\n----- Payroll Summary -----")
print("Employee:", name)
print("Gross Salary:", gross_salary)
print("Total Deductions:", total_deductions)
print("Final Net Salary:", net_salary)

if net_salary > 0:
    print("Salary processed successfully")
else:
    print("Salary calculation error")

print("\n----- End of Payroll Processing -----")

conn.close()