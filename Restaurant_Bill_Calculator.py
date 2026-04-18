# This Python program that calculates the total restaurant bill including service charge, tax, and tip.
def calculate_restaurant_bill(meal_cost):
    service_charge = meal_cost * 10/100
    amount_after_service = meal_cost + service_charge
    tax = amount_after_service * 5/100
    tip_amount = amount_after_service * 5/100
    total = amount_after_service + tax + tip_amount
    print(f"""
          Meal Cost: {meal_cost}
          Service Charge (10%): {service_charge}
          Amount after Service: {amount_after_service}
          Tax (5%): {tax}
          Tip (5%): {tip_amount}
          Total Bill: {total}""")
meal_cost = float(input("Enter Meal Cost: "))
calculate_restaurant_bill(meal_cost)
    



