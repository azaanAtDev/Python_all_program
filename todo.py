print("----------Todo List---------")
tasks = ["Learn Python lists", "Build a to-do app"]
print(tasks)

if tasks == []:
    print("Your to-do list is empty")
else:
    t1, t2 = tasks
    print(f"1. {t1}\n2. {t2}")
# enter choices
user_input = input("What task would you like to add? ")
tasks.append(user_input)
print("New task has been added to your list")
print(f"Tasks list after adding new task is: \n{tasks}")

if tasks == []:
    print("Your to-do list is empty")
else:
    t1, t2, t3 = tasks
    print(f"1. {t1}\n2. {t2}\n3. {t3}")
     
clear_list= input("Do you want to clear the whole list? ").lower()
if clear_list=="yes":
    tasks.clear()
    print("Your todo list has been cleared")
else: 
    user = input("Enter the number of task you want to remove: ").split()
    int_user = int(user)      
    index = int_user - 1 
    removed_task = tasks.pop(index)   
    print(f"'{removed_task}' has been removed.")   
    print(f"Your Final list of tasks is: \n{tasks}")
# Confirm the task was removed
print(f"'{removed_task}' has been removed.")
tasks = ["Learn Python", "Build a to-do app", "Read a book"]

# Display the list of tasks
print("Your current tasks:")
for i in range(len(tasks)):
    print(f"{i + 1}. {tasks[i]}")

# Prompt user for input
choice = input('Enter the number of the task you want to remove or type "clear" to delete all tasks: ')

if choice.lower() == "clear":
    # Clear the entire list
    tasks.clear()
    print("All tasks have been cleared.")
else:
    # Try to convert to integer and remove the task
    try:
        index_to_remove = int(choice) - 1
        if 0 <= index_to_remove < len(tasks):
            removed_task = tasks.pop(index_to_remove)
            print(f"'{removed_task}' has been removed.")
        else:
            print("Error: That number is out of range. Please enter a valid task number.")
    except ValueError:
        print("Error: Please enter a valid number or 'clear'.")
