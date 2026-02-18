annual_salary = float(input("Enter your annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: "))
total_cost = float(input("Enter the cost of your dream home: "))

#giving values
portion_down_payment = 0.25
annual_return = 0.04

# Conditions
down_payment = total_cost * portion_down_payment
current_savings = 0
monthly_salary = annual_salary / 12
monthly_return = annual_return / 12
months = 0

#using while loop
while current_savings < down_payment:
    current_savings += current_savings * monthly_return #adding monthly interest
    current_savings += monthly_salary * portion_saved  #adding money savings from salary
    months += 1

print("Number of months:", months)