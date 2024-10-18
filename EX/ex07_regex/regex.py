"""Regex."""
import re


def find_words(text: str) -> list:
    """
    Given string text, return all the words in that string.
    """
    match = re.findall(r"[A-Z,ÖÄÜÕ][a-zöäüõ]+", text)
    return match


def find_words_with_vowels(text: str) -> list:
    """
    Given string text, return all the words in that string that start with a vowel.
    """
    result = []
    match = re.findall(r"[A-Z,ÖÄÜÕ][a-zöäüõ]+", text)
    for a in match:
        if re.findall(r"[AEIOUÖÄÜÕ].+", a):
            result.append(a)
    return result


def find_sentences(text: str) -> list:
    """
    Given string text, return all sentences in that string.
    """
    match = re.findall(r"[A-ZÄÖÜÕ][^.?!]*[.?!]+", text)
    return match


def find_words_from_sentence(sentence: str) -> list:
    """
    Given a sentence, return all words in that sentence.
    """
    return re.findall(r"\w+|\d+", sentence)


def find_words_from_sentences_only(text: str) -> list:
    """
    Given string text, return all words in that string that are a part of a sentence in that string.
    """
    sentences = str(find_sentences(text))
    words = find_words_from_sentence(sentences)
    return words


def find_years(text: str) -> list:
    """
    Given string text, return a list of all 4-digit numbers (years) in that string.
    """
    match = re.findall(r"(?<!\d)(\d{4})(?!\d)", text)
    return [int(year) for year in match]


def find_phone_numbers(text: str) -> dict:
    """
    Given string text, return a dictionary of all the phone numbers in that text.
    """
    result = {}
    match = re.findall(r"(\+\d{3} ?)?(\d{7,8})", text)
    for area_code, number in match:
        if area_code == "":
            area_code = ""
        if " " in area_code:
            area_code = area_code.replace(" ", "")
        if area_code not in result:
            result[area_code] = []
        if area_code in result.keys():
            result[area_code].append(number)
    return result


if __name__ == '__main__':
    print(find_words('KanaMunaPelmeen!!ApelsinÕunMandariinKakaoHernesAhvenÖöbik'))
    # ['Kana', 'Muna', 'Pelmeen', 'Apelsin', 'Õun', 'Mandariin', 'Kakao', 'Hernes', 'Ahven']

    print(find_words_with_vowels('KanaMunaPelmeenApelsinÕunMandariinKakaoHernesAhvenÖöbik'))
    # ['Apelsin', 'Õun', 'Ahven']

    print(find_sentences('See on esimene - lause. See on ä teine lause! see ei ole lause. Aga kas see on? jah, oli.'))
    #->['See on esimene - lause.', 'See on ä teine lause!', 'Aga kas see on?']

    print(find_sentences('ei ole lause. See on!!! See ka...Ja see... See pole'))
    # ['See on!!!', 'See ka...', 'Ja see...']

    print(find_words_from_sentence("Super lause ää, sorry."))
    # ['Super', 'lause', 'ää', 'sorry']

    print(find_words_from_sentences_only(
        'See on esimene - ä lause. See, on teine: lause! see ei ole lause. Aga kas see on? jah, oli.'))
    # ['See', 'on', 'esimene', 'ä', 'lause', 'See', 'on', 'teine', 'lause', 'Aga', 'kas', 'see', 'on']

    print(find_years("1998sef672387fh3f87fh83777f777f7777f73wfj893w8938434343"))
    # [1998, 7777]

    print(find_phone_numbers("+372 56887364  +37256887364  +33359835647  56887364 +11 1234567 +327 1 11111111"))
    # {'+372': ['56887364', '56887364'], '+333': ['59835647'], '': ['56887364', '1234567', '11111111']}
