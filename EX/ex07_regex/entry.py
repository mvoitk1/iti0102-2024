"""Entry."""
import re
from xml.dom.minicompat import NodeList


def parse(row: str) -> tuple:
    """
    Parse string row into a tuple.

    The row has a first name, last name, ID code, phone number, date of birth and address.
    Only ID code is mandatory, other values may not be included.

    They can be found by the following rules:
    - Both the first name and last name begin with a capital letter and are followed by at least one lowercase letter
    - ID code is an 11-digit number
    - Phone number has the same rules applied as in the first part
    - Date of birth is in the form of dd-MM-YYYY
    - Address is everything else that's left

    :param row: given string to find values from
    :return: tuple of values found in given string groups[1], groups[2], groups[3], groups[4], groups[7]
    """
    result = ()
    match = re.findall(r"([A-Z][a-z]+)?([A-Z][a-z]+)?(\d{11})((\+\d{3})?\s?(\d{8}))?(\d{2}-\d{2}-\d{4})?(.+)?", row)
    if match:
        groups = match[0]
        result = (
            groups[0] if groups[0] != '' else None,
            groups[1] if groups[1] != '' else None,
            groups[2] if groups[2] != '' else None,
            groups[3] if groups[3] != '' else None,
            groups[6] if groups[6] != '' else None,
            groups[7] if groups[7] != '' else None
        )

    return result


if __name__ == '__main__':
    print(parse('PriitPann39712047623+372 5688736402-12-1998Oja 18-2,Pärnumaa,Are'))
    # ('Priit', 'Pann', '39712047623', '+372 56887364', '02-12-1998', 'Oja 18-2,Pärnumaa,Are')
    print()
    print(parse('39712047623+372 5688736402-12-1998Oja 18-2,Pärnumaa,Are'))
    # (None, None, '39712047623', '+372 56887364', '02-12-1998', 'Oja 18-2,Pärnumaa,Are')
    print()
    print(parse('PriitPann3971204762302-12-1998Oja 18-2,Pärnumaa,Are'))
    # ('Priit', 'Pann', '39712047623', None, '02-12-1998', 'Oja 18-2,Pärnumaa,Are')
    print()
    print(parse('PriitPann39712047623+372 56887364Oja 18-2,Pärnumaa,Are'))
    # ('Priit', 'Pann', '39712047623', '+372 56887364', None, 'Oja 18-2,Pärnumaa,Are')
    print()
    print(parse('39712047623'))
    # (None, None, '39712047623', None, None, None)
    print(parse('HeinoPlekk697120476235688736412-09-2020Tartu mnt 183,Tallinn,16881,Eesti'))