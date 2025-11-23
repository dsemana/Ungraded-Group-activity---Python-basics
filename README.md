# User Info Program

A Python program that collects user information, converts it to binary format, and saves it to a file.

## Overview     

This program demonstrates:
- Input validation
- Binary conversion (ASCII and numeric)
- File I/O operations with error handling
- Modular program design

## File Structure

The program is organized into four Python modules:

### 1. `helper_functions.py`
Contains core utility functions:
- **`validate_input(user_input)`**: Validates that input is a non-empty string
- **`convert_to_binary(text)`**: Converts strings to binary (ASCII) or numbers to binary format
- **`create_message(name, age, name_binary, age_binary)`**: Creates a formatted message with user info and binary representations

### 2. `file_manager.py`
Handles file operations with error handling:
- **`save_message(message)`**: Writes the message to `user_message.txt`
- **`read_message()`**: Reads and displays the saved message from `user_message.txt`

### 3. `greetings.py`
Provides user interface messages:
- **`show_intro()`**: Displays the welcome message
- **`show_exit_message()`**: Displays the goodbye message

### 4. `main_program.py`
Main entry point that orchestrates the program flow:
- **`get_user_info()`**: Collects and validates user name and age
- Main execution block that coordinates all functions

## How It Works

1. **Introduction**: The program displays a welcome message
2. **Input Collection**: 
   - Prompts for user's name (validates it's not empty)
   - Prompts for user's age (validates it's a number)
3. **Binary Conversion**:
   - Converts the name to binary using ASCII values (each character becomes 8-bit binary)
   - Converts the age to binary using Python's `bin()` function
4. **Message Creation**: Combines all information into a formatted message
5. **File Operations**:
   - Saves the message to `user_message.txt`
   - Reads and displays the saved message
6. **Exit**: Displays a goodbye message

## How to Run

### On Linux/Mac:
```bash
# Make executable (first time only)
chmod +x main_program.py

# Run directly
./main_program.py

# Or run with Python
python3 main_program.py
```

### On Windows:
```bash
python main_program.py
```

## Example Output

```
==============================
Welcome to the User Info Program
==============================
Enter your name: 
Invalid name! Please try again.
Enter your name: Herve
Enter your age: hi
Invalid age! Please enter a number.
Enter your age: 23
Hello Herve, you are 23 years old!
Name in binary: 01001000 01100101 01110010 01110110 01100101
Age in binary: 0b10111
Message saved successfully.
Reading saved message...
Hello Herve, you are 23 years old!
Name in binary: 01001000 01100101 01110010 01110110 01100101
Age in binary: 0b10111
Thank you for using the program. Goodbye!
```

## Binary Conversion Details

- **Names (strings)**: Each character is converted to its ASCII value, then to 8-bit binary format (e.g., 'H' → 01001000)
- **Ages (numbers)**: Converted to integer, then to binary using Python's `bin()` function (e.g., 23 → 0b10111)

## Error Handling

The program includes error handling for:
- Invalid name input (empty strings)
- Invalid age input (non-numeric values)
- File I/O errors (file not found, permission issues, etc.)

## Requirements

- Python 3.x
- No external dependencies required (uses only Python standard library)

