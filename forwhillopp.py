for  items in range(1,31):
        # print(i)
        print("start",items)
        if items %3==0 and items %5==0:
            print(items, "FizzBuzz")
        elif items %5==0:
            print("Buzz")
        elif items %3==0:
            print("Fizz")
        else:
            print(items)
    
for i in range(1,100):
    if i %3==0:
        print("Fizz")
    elif i %5==0:
        print("Buzz")

    elif i %3==0 and i %5==0:
        print("FizzBuzz")
    else:
        print(i)


students = ["Alice", "Bob", "Charlie"]
grades = [95, 88, 92]
ids = [101, 102, 103]

for student, grade, student_id in zip(students, grades, ids):
    print(f"IDS:  {student} - Grades: {grade} - Grade: {student_id}")



for i in range(1,100):
    if i %3 :
        print("FUZZ")
    elif i % 5:
        print("buzz")
    else:
        print("Do it again")


count = -4
while count < 5:
    print(f"Count is {count}")
    count += 1 # CRITICAL: Update the variable to avoid an infinite loop!
    break
print("Loop finished.")


# Example of 'break': Find the first number divisible by 7
numbers = [2, 5, 11, 14, 22, 21]
for num in numbers:
    if num % 7 == 0:
        print(f"Found a number divisible by 7: {num}")
        break # Exit the loop immediately

# Example of 'continue': Process only positive numbers
data = [10, 20, -5, 30, -1, 0]
for item in data:
    if item <= 0:
        continue # Skip this iteration and go to the next item
    print(f"Processing positive number: {item}")

# enumerate function is used in this 
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits, start=1):

    print(index , fruits)

# zip fuction is used in this:

name=["azan","salman","akram","abdullah"]
city=["mardan","peshwer","multan","lahore"]
grade=[12 , 23 , 45 , 56 ]
for names , citys, grades in zip(name,city,grade):
    print(f"The name is {names}\n The city is {citys}\n The grade is{grades}")



input=["nothiing","everything","yes"]
input2=["good","not_good","no"]
input3=[12 , 21 , 31]
for names , condition , value in zip(input,input2,input3):
        print(f"The names is {names}Their condition is{condition}their value is {value}")