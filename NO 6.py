#Student Pass/Fail Filter

def is_passed(student_score, passing_score):
    return student_score >= passing_score


# Example
print(is_passed(75, 70))
print(is_passed(60, 70))