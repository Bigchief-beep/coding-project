#  Store Loyalty Points System

def calculate_loyalty_points(total_transaction, member_status):
    if member_status == False:
        return 0

    points = total_transaction // 20000
    return points


# Example
print(calculate_loyalty_points(250000, True))
print(calculate_loyalty_points(250000, False))