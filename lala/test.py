def search_by_brand(all_phones: str, brand: str) -> list:
    """
    Search for phones by brand.

    The search is case-insensitive.
    """
    all_phones.upper()
    m = brand.upper()
    brands = []
    unique_case = []
    for char in all_phones.split(","):
        char1 = char.upper()
        if char1.count(m) >= 1:
            brands.append(char)
            unique_case.append(char)
    return unique_case