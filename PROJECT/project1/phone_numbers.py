"""Project 1."""


def add_country_code(number: str) -> str:
    """Check if number contains country code."""
    try:
        phone_number = number.split(" ", 1)[1]
    except IndexError:
        return f"+372 {number}"
    country_code = number.split(" ", 1)[0]
    if len(country_code) >= 1:
        return country_code + " " + phone_number


def is_valid(number: str) -> bool:
    """Check if number is valid."""
    try:
        if number[0] != "+":
            return False
    except IndexError:
        return False
    if not number.count(" ") == 1:
        return False
    if not number.split(" ")[1].isdigit():
        return False
    if not number.split(" ")[0][1:].isdigit():
        return False
    if len(number.split(" ")[1]) <= 6:
        return False
    else:
        return True


def remove_unnecessary_chars(number: str) -> str:
    """Remove unnecessary characters from the number."""
    number = number.strip()
    """Check if number has country code."""
    country_code_nr = ""
    phone_number_nr = ""
    has_country_code = number.startswith('+')
    """Iterate through characters and categorize them."""
    found_space = False
    for i, char in enumerate(number):
        if char.isdigit():
            if has_country_code and not found_space:
                country_code_nr += char
            else:
                phone_number_nr += char
        elif char == ' ' and country_code_nr:
            found_space = True
        elif char == '+':
            if i == 0:
                has_country_code = True
    if has_country_code and country_code_nr and phone_number_nr:
        return f"+{country_code_nr} {phone_number_nr}"
    elif phone_number_nr:
        return phone_number_nr
    elif country_code_nr:
        return country_code_nr
    else:
        return ""


def get_last_numbers(numbers: list[str], n: int) -> list[str]:
    """Return last n numbers."""
    m = len(numbers)
    return numbers[m - n:]


def get_first_correct_number(names: list[str], numbers: list[str], name: str) -> str | None:
    """Find first correct number and return it."""
    names = list([name.title() for name in names])
    for i in range(len(numbers)):
        if is_valid(numbers[i]) and name == names[i]:
            return numbers[i]
        else:
            continue


def correct_numbers(numbers: list[str]) -> list[str]:
    """Check if number is correct."""
    result = []
    for number in numbers:
        number = remove_unnecessary_chars(number)
        if is_valid(number):
            result.append(number)
        elif number.count(" ") == 0 and 7 <= len(number) <= 9999:
            result.append(add_country_code(number))
    return result


def get_names_of_contacts_with_correct_numbers(names: list[str], numbers: list[str]) -> list[str]:
    """Get names of contacts with correct numbers."""
    result = []
    names = list([name.title() for name in names])
    for number in numbers:
        if is_valid(number):
            numbers.index(number)
            result.append(names[numbers.index(number)])
        else:
            continue
    return result