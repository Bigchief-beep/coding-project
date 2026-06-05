#Dinner Split Bill Calculator

def calculate_split_bill(total_bill, number_of_people, tip_percentage):
    tip_amount = total_bill * (tip_percentage / 100)
    total_with_tip = total_bill + tip_amount
    amount_per_person = total_with_tip / number_of_people
    return amount_per_person


# Example
print(calculate_split_bill(300000, 4, 10))