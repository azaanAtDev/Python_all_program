# Make A list To Keep Task

tasks=[]

# function to add task 


def add_task(task):
    tasks.append(task)
    print(f"Task has been added in {task}")


# Display the task 

def display_task(task):
    if not task:
        print("NO task Yet Added")
    else:
        print("your task ")
        
# Remove Task 

def remove_task(task):
   display_task()
   if task:
       print(int(input("Enter the task you can been remove")))