def validate_input(user_input):
    """
    Checks if the input is not empty and is a string.
    Returns True or False.
    """
    return isinstance(user_input, str) and len(user_input.strip()) > 0


def convert_to_binary(text):
    """
    Converts any string into its binary form using ASCII values.
    If the input is a number, convert it to an integer and then to binary using bin().
    """
    # Check if the text is a number
    if text.isdigit():
        # Convert to integer and then to binary
        return bin(int(text))
    else:
        # Convert string to binary using ASCII values
        binary_list = []
        for char in text:
            # Convert each character to its ASCII value, then to binary
            binary_list.append(format(ord(char), '08b'))
        return ' '.join(binary_list)


def create_message(name, age, name_binary, age_binary):
    """
    Combines all details into a full sentence with binary representations.
    """
    message = f"Hello {name}, you are {age} years old!\n"
    message += f"Name in binary: {name_binary}\n"
    message += f"Age in binary: {age_binary}"
    return message

