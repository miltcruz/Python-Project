# 1. Display the menu options to the user
def display_menu():
    print("Menu Options:")
    print("1. Yes / No Check")
    print("2. Compare Two Numbers")
    print("3. Work with Text")
    print("4. Exit")


# 2. Loop trough the menu options until the user chooses to exit
running: bool = True

while running:

    # 3. Prompt the user to select an option
    display_menu()

    choice: str = input("Please select an option (1-4): ").strip()
    
    # 4. Validate the user's input
    if choice not in ["1", "2", "3", "4"]:
        print("Invalid selection. Please choose a valid option (1-4).")
        continue

    
    option: int = int(choice)

    # 5. Execute the corresponding action based on the user's selection
    if option == 1:
        answer = input("Are you happy? (yes/no): ").strip().lower()
        response: bool = True if answer == "yes" else False
        if response:
            print("That's great to hear!")
        else:
            print("I hope your day gets better!")
    elif option == 2:
        num1: float = float(input("Enter the first number: "))
        num2: float = float(input("Enter the second number: "))
        if num1 > num2:
            print(f"{num1} is greater than {num2}.")
        elif num1 < num2:
            print(f"{num1} is less than {num2}.")
        else:
            print(f"{num1} is equal to {num2}.")
    elif option == 3:
        text = input("Enter a word or phrase: ").strip()

        if text == "":
            print("You did not enter any text.")
        else:
            print("Uppercase:", text.upper())
            print("Lowercase:", text.lower())
            print("Length:", len(text))
    elif option == 4:
        # 6. Exit the program when the user chooses to do so
        running = False
        print("Exiting the program. Goodbye!")
    else:
        print("Invalid selection. Please choose a valid option (1-4).")





