contact_book = {
    "azan": "2233 - 1122",
    "salman": "0101 - 3333",
    "akram":"5656 - 7777",
}
# print their keys and values in same formait.
# for keys ,values in contact_book.item():
#     print(f"their name is {keys},their phone number is{values}")

# Prompt the user for a name. phone_number.
name=input("Enter a name :")
phone_number=int(input("Enter a number : "))
# Add the new name and number to the contact_book.
contact_book["name"]=phone_number
# Print a confirmation. Note that if the name already exists, this will update their number.
print(f"contact{name} has been added their number{phone_number}")
# Prompt user for name to search
name = input("Enter name to search: ")

# Use .get() to lookup contact
phone_number = contact_book.get(name)

if phone_number:
    print(f"Name: {name}, Phone Number: {phone_number}")
else:
    print(f"Sorry, '{name}' was not found in your contacts.")
# Prompt user for name to delete
name = input("Enter name to delete: ")

# Check if name exists and delete
if name in contact_book:
    del contact_book[name]
    print(f"Contact '{name}' has been deleted from your contacts.")
else:
    print(f"Sorry, '{name}' was not found in your contacts.")

# Print updated contact book
print("Updated Contact Book:", contact_book)