"""Project 2."""

import re


def is_correct_name(ingredient: str) -> bool:
    """
    Check if ingredient is correctly written.

    :param ingredient:
    :return: True or False
    """
    return ingredient.islower() and ingredient.isalpha()


def fix_names(ingredients: list) -> list:
    """
    Fix ingredient names in list.

    :param ingredients:
    :return:
    """
    result = []
    for ingredient in ingredients:
        ingredient = ingredient.lower()
        matches = re.findall(r"[a-z]+", ingredient)
        if matches:
            fixed_name = "".join(matches)
            result.append(fixed_name)
    return result


def pizza_at_index(pizzas: list, pizza: str) -> str:
    """
    Check if pizza is in list.

    :param pizzas:
    :param pizza:
    :return:
    """
    index = pizzas.count(pizza)
    if 0 <= index < len(pizzas):
        return pizzas[index]
    else:
        return ""


def format_orders(nr_order: list) -> dict:
    """
    Format orders from given list.

    :param nr_order:
    :return:
    """
    formatted_orders = {}
    for order in nr_order:
        order = order.lower()
        key = int(order[:order.index("&")])
        formatted_orders[key] = order[order.index("&") + 1:]
    return formatted_orders


def calculate_income(prices: str) -> float:
    """
    Calculate income from given prices.

    :param prices:
    :return:
    """
    if len(prices) < 5:
        return 0
    if prices[0].isdigit() and prices[1].isdigit() and prices[2] == "." and prices[3].isdigit() and prices[4].isdigit():
        price = float(prices[:5])
        return price + calculate_income(prices[4:])
    return calculate_income(prices[1:])


def switch_keys_and_values(pizza_orders: dict) -> dict:
    """
    Switch keys and values from given pizza order.

    :param pizza_orders:
    :return:
    """
    results = {}
    for values in pizza_orders.values():
        for value in values:
            if value not in results:
                results[value] = []
    for key, values in pizza_orders.items():
        for value in values:
            results[value].append(key)
    return results


def count_ingredients(menu: dict, order: list) -> dict | None:
    """
    Count ingredients in given menu.

    :param menu:
    :param order:
    :return:
    """
    ingredients = []
    for pizza in order:
        if pizza not in menu.keys():
            return {}
        else:
            ingredients.append(menu[pizza])
    result = {}
    for ingredient in ingredients:
        if ingredient:
            for ingredient in ingredient:
                if ingredient not in result:
                    result[ingredient] = 0
                result[ingredient] += 1
    return result


def match_pizzas_with_prices(pizzas: list, prices: list) -> list:
    """
    Remove recurring and wronly written pizzas from given list.

    :param pizzas:
    :param prices:
    :return:
    """
    correct_pizzas = []
    for pizza in pizzas:
        if is_correct_name(pizza):
            if pizza not in correct_pizzas:
                correct_pizzas.append(pizza)
    result = []
    if len(correct_pizzas) == len(prices):
        for index, pizza in enumerate(correct_pizzas):
            tuple = (pizza, prices[index])
            result.append(tuple)
    return result


if __name__ == "__main__":
    print("is_correct_name:")
    print(is_correct_name("pizza"))  # -> True
    print(is_correct_name("Burger1"))  # -> False
    print("______\nfix_names:")
    print(fix_names(["pizza", "bUrg1er1", "", "Fr_ies"]))  # -> ['pizza', 'burger', 'fries']
    print("______\npizza_at_index:")
    print(pizza_at_index(["pepperoni", "kanapitsa", "juustupitsa"], "juustupitsa"))  # -> "kanapitsa"
    print(pizza_at_index(["pepperoni", "kanapitsa", "juustupitsa"], "kärbsepitsa"))  # -> "pepperoni"
    print("______\nformat_orders:")
    print(format_orders(["5&Kanapitsa", "1&pepperoni", "20&MeXican"]))  # -> {5: "kanapitsa", 1: "pepperoni", 20: "mexican"}
    print("______\ncalculate_income:")
    print(calculate_income("15.03*05.99|)=01.20&.$50.37"))  # -> 72.59
    print(calculate_income("15.03*05.99|00.01)=01.20&.$50.37"))  # -> 72.60
    print(calculate_income("15.3*0599|0001)=0.20&.$50.7"))  # -> 0
    print("______\nswitch_keys_and_values:")
    print(switch_keys_and_values({"kanapitsa": [1, 5, 3, 4], "juustupitsa": [1, 2], "pepperoni": [1, 5, 3]}))  # -> {1: ["kanapitsa", "juustupitsa", "pepperoni"], 5: ["kanapitsa", "pepperoni"], 3: {"kanapitsa", "pepperoni"], 4: ["kanapitsa"], 2: ["juustupitsa"]}
    print("______\ncount_ingredients:")
    print(count_ingredients({"margarita": ["juust", "tomat", "kaste"], "pepperoni": ["juust", "kaste", "pepperoni"]}, ["margarita", "margarita", "pepperoni"]))  # -> {"juust": 3, "kaste": 3, "tomat": 2, "pepperoni": 1}
    print(count_ingredients({"margarita": ["juust", "tomat", "kaste"], "pepperoni": ["juust", "kaste", "pepperoni"]}, ["margarita", "margarita", "pepperoni", "karbsepitsa"]))  # -> {}
    print("______\nmatch_pizzas_with_prices:")
    print(match_pizzas_with_prices(["pepperoni", "margarita", "ch7eese", "cheese", "margarita"], [3.99, 4.99, 3.99]))  # -> [("pepperoni", 3.99), ("margarita", 4.99), ("cheese", 3.99)]
