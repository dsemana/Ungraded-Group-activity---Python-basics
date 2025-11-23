#!/usr/bin/env python3

from helper_functions import validate_input, convert_to_binary, create_message
from file_manager import save_message, read_message
from greetings import show_intro, show_exit_message


def get_user_info():
    """
    Uses a while loop to ask for the user's name and age.
    Validates the inputs and returns both once valid.
    """
    name = ""
    age = ""
    
    # Get and validate name
    while True:
        name = input("Enter your name: ")
        if validate_input(name):
            break
        else:
            print("Invalid name! Please try again.")
    
    # Get and validate age
    while True:
        age = input("Enter your age: ")
        if age.isdigit():
            break
        else:
            print("Invalid age! Please enter a number.")
    
    return name, age


if __name__ == "__main__":
    # Display introduction
    show_intro()
    
    # Get user information
    name, age = get_user_info()
    
    # Convert both values to binary
    name_binary = convert_to_binary(name)
    age_binary = convert_to_binary(age)
    
    # Create the final message
    message = create_message(name, age, name_binary, age_binary)
    
    # Display the message
    print(message)
    
    # Save the message to a file
    save_message(message)
    
    # Read and display the saved file
    read_message()
    
    # Display exit message
    show_exit_message()

