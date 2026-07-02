# Name:  Thathsilu Jayasinghe
# Student Number:  10687587

# This file is provided to you as a starting point for the "admin.py" program of the Project
# of Programming Principles in Summer School, 2025.  It aims to give you just enough code to help ensure
# that your program is well structured.  Please use this file as the basis of your work.
# You are not required to reference it.

# The "pass" command tells Python to do nothing.  It is simply a placeholder to ensure that the starter file runs smoothly.
# They are not needed in your completed program.  Replace them with your own code as you complete the assignment.


# Import the necessary module(s).
import json


# This function repeatedly prompts for input until something other than whitespace is entered.
# See Point 1 of the "Functions in admin.py" section of the assignment brief.
def input_something(prompt):
    """Repeatedly prompts for input until something other than whitespace is entered."""
    while True:
        value = input(prompt).strip()
        if value:  
            return value


# This function repeatedly prompts for input until a float with a minimum of 0 is entered.
# See Point 2 of the "Functions in admin.py" section of the assignment brief.
def input_float(prompt):
    """Repeatedly prompts for input until a float >= 0 is entered."""
    while True:
        try:
            value = float(input(prompt))
            if value >= 0:
                return value
            print("Please enter a number greater than or equal to 0.")
        except ValueError:
            print("Please enter a valid number.")


# This function opens "data.txt" in write mode and writes the data to it in JSON format.
# See Point 3 of the "Functions in admin.py" section of the assignment brief.
def save_data(data):
    """Opens data.txt in write mode and writes the data to it in JSON format."""
    with open('data.txt', 'w') as file:
        json.dump(data, file, indent=2)


# Here is where you attempt to open data.txt and read the data into a "data" variable.
# If the file does not exist or does not contain JSON data, set "data" to an empty list instead.
# This is the only time that the program should need to read anything from the file.
# See Point 1 of the "Requirements of admin.py" section of the assignment brief.
try:
    with open('data.txt', 'r') as file:
        data = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    data = []


# Print welcome message, then enter the endless loop which prompts the user for a choice.
# See Point 2 of the "Requirements of admin.py" section of the assignment brief.
# The rest is up to you.
print('Welcome to the Fruit Quiz Admin Program.')

while True:
    print('\nChoose [a]dd, [l]ist, [s]earch, [v]iew, [d]elete or [q]uit.')
    choice = input('> ').lower()
        
    if choice == 'a':
        # Add a new fruit.
        # See Point 3 of the "Requirements of admin.py" section of the assignment brief.
        name = input_something("Enter the name of the fruit: ")
        
        # Check if fruit already exists 
        if any(fruit['name'].lower() == name.lower() for fruit in data):
            print("That fruit already exists!")
            continue
            
        print("\nEnter the following nutritional information (per 100g):")
        energy = input_float("Energy (calories): ")
        fibre = input_float("Dietary Fibre (g): ")
        sugar = input_float("Sugar (g): ")
        potassium = input_float("Potassium (mg): ")
        
        # Add new fruit
        fruit = {
            "name": name,
            "energy": energy,
            "fibre": fibre,
            "sugar": sugar,
            "potassium": potassium
        }
        data.append(fruit)
        save_data(data)
        print("\nFruit has been added to the data!")

    elif choice == 'l':
        # List the current fruit.
        # See Point 4 of the "Requirements of admin.py" section of the assignment brief.
        if not data:
            print("No fruit saved")
        else:
            for i, fruit in enumerate(data, 1):
                print(f"{i}. {fruit['name']}")

    elif choice == 's':
        # Search the current fruit.
        # See Point 5 of the "Requirements of admin.py" section of the assignment brief.
        if not data:
            print("No fruit saved")
        else:
            term = input_something("Enter search term: ")
            found = False
            for i, fruit in enumerate(data, 1):
                if term.lower() in fruit['name'].lower():
                    print(f"{i}. {fruit['name']}")
                    found = True
            if not found:
                print("No results found")

    elif choice == 'v':
        # View a fruit.
        # See Point 6 of the "Requirements of admin.py" section of the assignment brief.
        if not data:
            print("No fruit saved")
        else:
            try:
                index = int(input("Enter the number of the fruit to view: ")) - 1
                if 0 <= index < len(data):
                    fruit = data[index]
                    print(f"\nDetails of {fruit['name']} (per 100g):")
                    print(f"Energy: {fruit['energy']} calories")
                    print(f"Dietary Fibre: {fruit['fibre']}g")
                    print(f"Sugar: {fruit['sugar']}g")
                    print(f"Potassium: {fruit['potassium']}mg")
                else:
                    print("Invalid index number")
            except ValueError:
                print("Invalid index number")

    elif choice == 'd':
        # Delete a fruit.
        # See Point 7 of the "Requirements of admin.py" section of the assignment brief.
        if not data:
            print("No fruit saved")
        else:
            try:
                index = int(input("Enter the number of the fruit to delete: ")) - 1
                if 0 <= index < len(data):
                    del data[index]
                    save_data(data)
                    print("Fruit deleted")
                    print("The item has been deleted from the text file!")
                else:
                    print("Invalid index number")
            except ValueError:
                print("Invalid index number")

    elif choice == 'q':
        # Quit the program.
        # See Point 8 of the "Requirements of admin.py" section of the assignment brief.
        print("Goodbye!")
        break

    else:
        # Print "invalid choice" message.
        # See Point 9 of the "Requirements of admin.py" section of the assignment brief.
        print("Invalid choice")
        if not data:
            print("Enter 'a' to add your first fruit!")


# If you have been paid to write this program, please delete this comment.
