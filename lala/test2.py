def search_by_brand(all_phones: str, brand: str) -> list:
    """
    Search for phones by brand.

    The search is case-insensitive.
    """
    all_phones.upper()
    brand.upper()
    phone = []
    for word in all_phones.split(","):
        brands = word.split(" ")[0:]
        brands1 = " ".join(word.split(" ")[0:])

        if brand in brands:
            phone.add(brands1)
    return phone