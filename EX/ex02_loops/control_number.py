"""Control number."""


def control_number(encrypted_string: str) -> bool:
    """
    Given encrypted string that has a control number in the end of it, return True if correct, else False.

    Calculating the correct control number:
    1. Start the calculation from 0.
    2. Add 1 for every lowercase occurrence.
    3. Add 2 for every uppercase occurrence.
    4. Add 5 for any of the following symbol occurrences: "?!@#".
    Other symbols/letters/digits don't affect the result.

    NB! If for example the number you come up with is 25, you only have to check the last two digits of the string.
    e.g. control_number("?!?!#4525") -> True, because it ends with 25.

    :param encrypted_string: encrypted string
    :return: validation
    """
    total = 1
    lowercase = sum(1 for lower in encrypted_string if lower.islower())
    uppercase = sum(2 for upper in encrypted_string if upper.isupper())
    symbols = sum(5 for symbol in encrypted_string if symbol in '?!@#')
    numbers = encrypted_string[-2:]
    total = lowercase + uppercase + symbols
    if numbers[-2].isdigit() and numbers[-1].isdigit():
        num = int(numbers)
        return num == total
    elif numbers[-1].isdigit():
        num = int(numbers[-1])
        return num == total

if __name__ == '__main__':
    print(control_number("mE0W5"))  # True
    print(control_number("SomeControlNR?20"))  # False
    print(control_number("False?Nr9"))  # False
    print(control_number("#Hello?!?26"))  # True
    print(control_number("3423982340000000.....///....0"))  # True
    print(control_number("#Shift6"))  # False
