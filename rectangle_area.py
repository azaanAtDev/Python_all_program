tasks = ["Learn Python lists", "Build a to-do app"]
if len(tasks) == 0:
    print("Your to-do list is empty!")
else:
    print("Your current tasks:")
    print("1. " + tasks[0])
    print("2. " + tasks[1])
new_task = input("What task would you like to add? ")
tasks.append(new_task)
print("Updated To-Do List:")
print("1. " + tasks[0])
print("2. " + tasks[1])
print("3. " + tasks[2])