"""Project 1"""


def add_country_code(number: str) -> str:
    """Check if number contains country code"""
    if number[0:4] != "+372":
        return "+372 " + number
    else:
        return number


def is_valid(number: str) -> bool:
    """Check if number is valid"""
    if number[0] != "+":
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


def get_last_numbers(numbers: list[str], n: int) -> list[str]:
    m = len(numbers)
    if n <= 0:
        return []
    if n > len(numbers):
        return numbers
    return numbers[m-n:]


if __name__ == "__main__":
    print(add_country_code("1234567"))  # => "+372 1234567"
    print(add_country_code("+372 1234567"))  # => "+372 1234567"
    print(is_valid("+372 1234567")) #=> True
    print(is_valid("+1 1234567")) # => True
    print(is_valid("+3721234567")) # => False
    print(is_valid("+372 123456")) # => False
    print(is_valid("+372A12345*7")) # => False
    print(get_last_numbers(["+372 1234567", "1234567", "+1 234567890"], 2)) # => ["1234567", "+1 234567890"]
    print(get_last_numbers(["+372 1234567"], 3)) # => ["+372 1234567"]
    print(get_last_numbers(["+372 1234567", "1234567", "+1 234567890"], 0)) # => []