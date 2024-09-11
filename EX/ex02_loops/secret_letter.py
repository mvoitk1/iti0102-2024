"""Secret letter."""


def secret_letter(letter: str) -> bool:
    """
    Check if the given secret letter follows all the necessary rules. Return True if it does, else False.

    Rules:
    1. The letter has more uppercase letters than lowercase letters.
    2. The sum of digits in the letter has to be equal to or less than the amount of uppercase letters.
    3. The sum of digits in the letter has to be equal to or more than the amount of lowercase letters.

    :param letter: secret letter
    :return: validation
    """

    uppercase_count = sum(1 for num in letter if num.isupper())
    lowercase_count = sum(1 for num in letter if num.islower())
    digits_count = sum(int(num) for num in letter if num.isdigit())
    print(uppercase_count, lowercase_count, digits_count)
    if uppercase_count < lowercase_count:
        return "False"
    elif digits_count > uppercase_count:
        return "False"
    elif digits_count < lowercase_count:
        return "False"
    else:
        return "True"


if __name__ == '__main__':
    print(secret_letter("sOMEteSTLETTer8"))  # True
    print(secret_letter("thisisNOTvaliD4"))  # False
    print(secret_letter("TOOMANYnumbers99"))  # False
    print(secret_letter("anotherVALIDLETTER17"))  # True
    print(secret_letter("CANBENOLOWERCASENODIGITS"))  # True
