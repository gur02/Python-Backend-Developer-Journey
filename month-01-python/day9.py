marks = {"Aarav": 8, "Simran": 92}

student = input("Student name: ").strip().title()
score = marks.get(student)

if score is not None:
    print(f"{student}: {score}")
else:
    print("Not found")

marks["Rohan"] = 79

for name, value in marks.items():
    print("-", name,value)