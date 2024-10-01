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


def remove_unnecessary_chars(number: str) -> str:
    """Remove unnecessary characters"""
    result = ""
    for i in number:
        if i.isdigit():
            result += i
    if result[3:] is "":
        return result[:3]
    if result[:3] == "372":
        return "+372 " + result[3:]
    else:
        return result


def get_last_numbers(numbers: list[str], n: int) -> list[str]:
    """return last n numbers"""
    m = len(numbers)
    if n <= 0:
        return []
    if n > len(numbers):
        return numbers
    return numbers[m-n:]

"""
def correct_numbers(numbers: list[str]) -> list[str]:
"""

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
    print(remove_unnecessary_chars("+372 *1234567a"))  # => "+372 1234567"
    print(remove_unnecessary_chars("+++37ooo2 1234+AAA567"))  # => "+372 1234567"
    print(remove_unnecessary_chars(" 123+h n456!7"))  # => "1234567"
    print(remove_unnecessary_chars("+abc 55fd"))  # => "55"
    print(remove_unnecessary_chars("+abc   ++ "))  # => ""
    print(remove_unnecessary_chars("+372 adbbcc%$"))  # => "372"

    """
    print(correct_numbers(["+372 12345", "1234567", "+111 23456789", "456"])) # => ["+372 1234567", "+111 23456789"]
    print(correct_numbers(["1234567", "+1 234567890", "5551234", "+372 51234567", "+372 59876543"])) # => ["+372 1234567", "+1 234567890", "+372 5551234", "+372 51234567", "+372 59876543"]
    print(correct_numbers(["+372 123456", "+44 1234567AAA", "555-1234"])) # => ["+44 1234567", "+372 5551234"]
    print(correct_numbers(["555-1234", "123", "AAAAA"])) # => ["+372 5551234"]
    print(correct_numbers(["5234", "123", "A8AA", "+1 12345"])) # => []
    """