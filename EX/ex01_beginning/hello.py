"""EX01 Hello."""

"""
Print Hello
Example output:

What is your name? Mari
Hello, Mari! Enter a random number: 5
Great! Now enter a second random number: 4
5 + 4 is 9

"""
nimi = input("What is your name? ")
arv_1 = int(input(f"Hello, {nimi}! Enter a random number!: "))
arv_2 = int(input("Great! Now enter a second random number: "))
print(arv_1, "+", arv_2, "is", int(arv_1 + arv_2))
