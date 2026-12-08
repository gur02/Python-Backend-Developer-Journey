tasks = ["Buy milk" , "Code Python"]
print(tasks[0])
print(tasks)

tasks.append("Push GitHub")
tasks.remove("Buy milk")

new_tasks = input("Add a tasks: ").strip()
if new_tasks:
    tasks.append(new_tasks)

for item in tasks :
    print("-" , item)
