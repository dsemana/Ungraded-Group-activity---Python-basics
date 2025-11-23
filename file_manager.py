def save_message(message):
    """
    Writes the message to a file named user_message.txt.
    Prints confirmation after saving.
    """
    try:
        with open('user_message.txt', 'w') as file:
            file.write(message)
        print("Message saved successfully.")
    except Exception as e:
        print(f"Error saving message: {e}")


def read_message():
    """
    Reads the saved message and prints it.
    Uses try and except to handle file errors gracefully.
    """
    try:
        print("Reading saved message...")
        with open('user_message.txt', 'r') as file:
            content = file.read()
            print(content)
    except FileNotFoundError:
        print("Error: File 'user_message.txt' not found.")
    except Exception as e:
        print(f"Error reading message: {e}")

