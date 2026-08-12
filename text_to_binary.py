"""Convert each character in text to its binary Unicode representation.

Credit: Senior Rahnama
GitHub: https://github.com/SeniorRahnama
"""


def number_to_binary(number):
    """Convert a non-negative integer to a binary string without using bin."""
    # Zero is a special case; the original version returned an incorrect value.
    if number == 0:
        return "0"

    binary = ""

    # Repeated division by 2 builds the bits from right to left.
    while number > 0:
        remainder = number % 2
        binary = str(remainder) + binary
        number //= 2

    return binary


def program(text):
    """Print the binary code of every character in the given text."""
    for character in text:
        # ord returns the character's Unicode number, including for Persian text.
        unicode_number = ord(character)
        binary_result = number_to_binary(unicode_number)

        # repr makes spaces, line breaks, and other invisible characters visible.
        print(f"{character!r} -> {unicode_number} -> {binary_result}")


def ask():
    """Read text from the user and start the conversion."""
    text = input("متن را وارد کنید => ")
    program(text)


if __name__ == "__main__":
    ask()
