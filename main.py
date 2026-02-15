# Python program to check whether the given character is an alphabet or not


def is_alphabet(ch):
    """Check whether the given character is an alphabet."""
    return ch.isalpha()


if __name__ == "__main__":
    ch = input("Enter a single character: ")
    if is_alphabet(ch):
        print(f"'{ch}' is an alphabet.")
    else:
        print(f"'{ch}' is NOT an alphabet.")


