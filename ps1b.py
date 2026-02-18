annual_salary = float(input("Enter your starting annual salary: "))
portion_saved = float(input("Enter the percent of your salary to save, as a decimal: "))
total_cost = float(input("Enter the cost of your dream home: "))
semi_annual_raise = float(input("Enter the semi-annual raise, as a decimal: "))

#giving values
portion_down_payment=0.25
down_payment = total_cost * portion_down_payment
current_savings = 0
annual_return = 0.04

months = 0

# using while loop
while current_savings < down_payment:
    
    current_savings = current_savings + (current_savings * annual_return / 12)  # monthly interest
    monthly_salary = annual_salary / 12                                          # monthly salary
    current_savings = current_savings + (monthly_salary * portion_saved)        # adding monthly savings
    
    months = months + 1
    
    # after every 6 months, increase in salary
    if months % 6 == 0:
        annual_salary = annual_salary + (annual_salary * semi_annual_raise)

print("Number of months:", months)