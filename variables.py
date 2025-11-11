tasks=["Learn python lists", "Bulid a to to_do app" ]
print(tasks)
if tasks == []:
    print("Your to do list is empty ")
else:
    t1,t2=tasks
    print(f"the first number is {t1},\n The second number is {t2}")
user=input("what task you would like to add ")
tasks.append(user)
print("New task has been added",tasks)    


if tasks == []:
    print("Your to do list is empty ")
else:
    t1,t2, t3=tasks
    print(f"the first number is {t1},\n The second number is {t2}, \n The third number is {t3}")
user_clear=input("do you want to remove the whole list")
if user_clear == "yes":
    print("your to do list is clear ")
else:
    print("your to do list is cannot clear ")