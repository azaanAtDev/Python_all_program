user={
"name":"azan",
"city":"mardan",
"id":23
}

# adding in dcitonaries
user["age"]=21
print(user)

# adjusting in value:
user["age"]=19
print(user)

# read or access
print(user["age"])

# .get method will be used

new_value=user.get("father name", "unknow")
print(new_value)

# for keys and value both finnd (advance dictonaries)
for keys , value in user.items():
    print(f"the keys is {keys}\n the value is {value}")