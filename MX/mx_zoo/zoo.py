"""A small exercise in zookeeping."""
import math
from functools import reduce


def parse_animal(animal_str: str) -> list:
    """
    Parse a string containing animal data and return a structured list.

    The input string is expected to be in the format:
    "species,scientific_name,age_up_to,weight_range,height_range,diet,habitat"

    The returned list structure is as follows:
    [species, scientific_name, age_up_to, [min_weight, max_weight], [min_height, max_height], diet, habitat]

    Example:
    Input:  "African bush elephant,Loxodonta africana,70,3000-6000,2.2-4,herbivorous,savannah"
    Output: ['African bush elephant', 'Loxodonta africana', 70, [3000.0, 6000.0], [2.2, 4.0], 'herbivorous', 'savannah']

    :param animal_str: The input string containing animal data.
    :return: A list containing structured animal data.
    """
    parts = animal_str.split(',')
    species = parts[0]
    scientific_name = parts[1]
    age_up_to = int(parts[2].strip())
    min_weight, max_weight = map(float, parts[3].split("-"))
    min_height, max_height = map(float, parts[4].split("-"))
    diet = parts[5]
    habitat = parts[6]
    return [
        species,
        scientific_name,
        age_up_to,
        [min_weight, max_weight],
        [min_height, max_height],
        diet,
        habitat
    ]


def list_species_and_scientific_names(animal_data: list) -> list:
    """
    Extract and return species' common and scientific names from the given animal data.

    The function maps through the provided list and returns a list of tuples.
    Each tuple contains the common name (species name) as the first element
    and the scientific name as the second element.

    Reminder: [species, scientific_name, age_up_to, [min_weight, max_weight], [min_height, max_height], diet, habitat]

    :param animal_data: List of structured animal data.
    :return: List of tuples, where each tuple is structured as (common_name, scientific_name).
    """
    result = []
    for animal in animal_data:
        result.append((animal[0], animal[1]))
    return result


def animals_starting_with(animal_data: list, letter: str) -> list:
    """
    Return a list of animals where the common name starts with the provided letter.

    For instance, if the letter is 'A', it would return animals like 'Aardvark' or 'Antelope'.

    Reminder: [species, scientific_name, age_up_to, [min_weight, max_weight], [min_height, max_height], diet, habitat]

    :param animal_data: A list containing details about multiple animals.
    :param letter: The starting letter to filter animals by.
    :return: An alphabetically sorted list of common names of animals that start with the given letter.
    """
    return sorted(
        map(lambda animal: animal[0], filter(lambda animal: animal[0].startswith(letter), animal_data))
    )


def find_how_many_pumpkins_are_needed_to_feed_animals(animal_data: list) -> int:
    """
    Calculate the number of pumpkins required to feed all herbivorous and omnivorous animals over winter.

    Assumptions:
    1. There are 2 animals of each species.
    2. Each animal consumes an average of 6% of its body weight in pumpkins daily.
    3. A pumpkin weighs 3kg.
    4. Winter lasts 90 days.

    Reminder: [species, scientific_name, age_up_to, [min_weight, max_weight], [min_height, max_height], diet, habitat]

    :param animal_data: List of structured animal data.
    :return: Total number of pumpkins needed, rounded up to the nearest whole number.
    """
    def calculate_pumpkins(acc, animal):
        diet = animal[5].strip().lower()
        if diet in ["herbivorous", "omnivorous"]:
            min_weight, max_weight = animal[3]
            avg_weight = (min_weight + max_weight) / 2
            daily_pumpkin_weight = avg_weight * 0.06
            total_weight_per_animal = daily_pumpkin_weight * 90
            total_weight_two_animals = total_weight_per_animal * 2