"""Email validation."""

#

def has_at_symbol(email: str):
    """kontrollib, kas funktsiooni argumendina antud emaili aadress sisaldab @-sümbolit."""
    if email.count('@'):
        return True
    else:
        return False


def is_valid_username(email: str):
    """kontrollib, kas funktsiooni argumendina antud emaili aadressi kasutajanime osa (osa enne @-sümbolit) sisaldab erisümboleid."""
    m = email.replace(".", "x")
    atloc = email.rfind("@")
    return m[:atloc].isalnum()


def find_domain(email: str):
    """leiab funktsiooni argumendina saadud emaili aadressist üles domeeni nime (osa pärast @-sümbolit) ja tagastab selle sõnena."""
    atloc = email.rfind("@")
    return email[atloc + 1:]


def is_valid_domain(email: str):
    """kotrollib, kas funktsiooni argumendina saadud emaili aadressis sisalduv domeeninimi (selle saab leida eelmist funktsiooni kasutades) on korrektne."""

    m = find_domain(email).rfind(".")
    if find_domain(email).count(".") > 1:
        return False
    if not find_domain(email).replace(".", "").isalnum():
        return False
    if find_domain(email).rfind(".") > 10:
        return False
    if find_domain(email).rfind(".") < 3:
        return False
    if find_domain(email)[::-1].find(".") > 5:
        return False
    if find_domain(email)[::-1].find(".") < 2:
        return False
    else:
        return True


def is_valid_email_address(email: str):
    """kontrollib terve funktsiooni argumendina saadud emaili aadressi korrektsust kasutades varem kirjutatud funktsioone."""
    if has_at_symbol(email) == False:
        return False
    if is_valid_username(email) == False:
        return False
    if is_valid_domain(email) == False:
        return False
    else:
        return True


def create_email_address(domain: str, username: str):
    """koostab funktsiooni argumendina saadud domeeninimest ja kasutajanimest korrektse emailiaadressi kui see on võimalik."""
    new_email = f"{username}@{domain}"
    if is_valid_email_address(new_email) == False:
        return "Cannot create a valid email address using the given parameters!"
    else:
        return new_email


if __name__ == '__main__':
    print("Email has the @ symbol:")
    print(has_at_symbol("joonas.kivi@gmail.com"))  # -> True
    print(has_at_symbol("joonas.kivigmail.com"))  # -> False

    print("\nUsername has no special symbols:")
    print(is_valid_username("martalumi@taltech.ee"))  # -> True
    print(is_valid_username("marta.lumi@taltech.ee"))  # -> True
    print(is_valid_username("marta lumi@taltech.ee"))  # -> False
    print(is_valid_username("marta&lumi@taltech.ee"))  # -> False
    print(is_valid_username("marta@lumi@taltech.ee"))  # -> False

    print("\nFind the email domain name:")
    print(find_domain("karla.karu@saku.ee"))  # -> saku.ee
    print(find_domain("karla.karu@taltech.ee"))  # -> taltech.ee
    print(find_domain("karla.karu@yahoo.com"))  # -> yahoo.com
    print(find_domain("karla@karu@yahoo.com"))  # -> yahoo.com

    print("\nCheck if the domain is correct:")
    print(is_valid_domain("pihkva.pihvid@ttu.ee"))  # -> True
    print(is_valid_domain("metsatoll@gma&il.com"))  # -> False
    print(is_valid_domain("ewewewew@i.u.i.u.ewww"))  # -> False
    print(is_valid_domain("pannkook@m.oos"))  # -> False

    print("\nIs the email valid:")
    print(is_valid_email_address("DARJA.darja@gmail.com"))  # -> True
    print(is_valid_email_address("DARJA=darjamail.com"))  # -> False

    print("\nCreate your own email address:")
    print(create_email_address("hot.ee", "vana.ema"))  # -> vana.ema@hot.ee
    print(create_email_address("jaani.org", "lennakuurma"))  # -> lennakuurma@jaani.org
    print(create_email_address("koobas.com",
                               "karu&pojad"))  # -> Cannot create a valid email address using the given parameters!

