starting_salary = float(input("Enter the starting salary: "))

#giving values
portion_down_payment=0.25
total_cost = 1000000
down_payment = total_cost * portion_down_payment
annual_return = 0.04
semi_annual_raise = 0.07
months = 36

#using function to calculate the savings in 36 months
def calculate_savings(rate):
    current_savings = 0
    annual_salary = starting_salary

    for month in range(1, months + 1):
        monthly_salary = annual_salary / 12
        current_savings += current_savings * annual_return / 12
        current_savings += monthly_salary * rate

     #checking if it is possible to pay the down payment in 3 years
        if month % 6 == 0:
            annual_salary += annual_salary * semi_annual_raise

    return current_savings


# Checking if it is possible with 100% savings
if calculate_savings(1.0) < down_payment:
    print("It is not possible to pay the down payment in three years.")
else:
    low = 0
    high = 10000
    steps = 0
    best_rate = 0

    while low <= high:
        steps += 1
        mid = (low + high) // 2
        rate = mid / 10000

        current_savings = calculate_savings(rate)

        if abs(current_savings - down_payment) <= 100:
            best_rate = rate
            break
        elif current_savings < down_payment:
            low = mid + 1
        else:
            high = mid - 1

    print("Best savings rate:", round(best_rate, 4))
    print("Steps in bisection search:", steps)