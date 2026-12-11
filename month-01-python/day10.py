def get_grade(score):
    if score >= 90:
        return "A" 
    elif score >= 75:
        return "B"
    return "C" 
def show_result(name, score):
    grade = get_grade(score)
    return f"{name} - Grade {grade}"
print(show_result("Simran" , 79))
print(show_result("Rohan",79))
    