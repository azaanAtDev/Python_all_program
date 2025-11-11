print("Welcome! You can enter numbers one by one.")
print("Type 'done' when you're finished.")

numbers = []

while True:
    user_input = input("Enter a number or 'done': ")
    
    if user_input.lower() == "done":
        break

    try:
        number = float(user_input)
        numbers.append(number)
    except ValueError:
        print("Invalid input. Please enter a number or 'done'.")
        continue

if not numbers:
    print("No numbers were entered.")
else:
    # Filter positive numbers
    positive_numbers = [num for num in numbers if num > 0]
    
    if not positive_numbers:
        print("No positive numbers were entered.")
    else:
        # Calculate statistics
        count = len(positive_numbers)
        total = sum(positive_numbers)
        average = total / count
        maximum = max(positive_numbers)
        minimum = min(positive_numbers)
        
        # Print results
        print("\nAnalysis Results:")
        print("Count:", count)
        print("Sum:", total)
        print("Average:", average)
        print("Max:", maximum)
        print("Min:", minimum)
