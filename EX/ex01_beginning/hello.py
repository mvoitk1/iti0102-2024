"""EX01 Hello."""

"""
Print Hello
Example output:

What is your name? Mari
Hello, Mari! Enter a random number: 5
Great! Now enter a second random number: 4
5 + 4 is 9

"""
print("What is your name?")
nimi = input()
print("Hello," " " + nimi + "!" + " " "Enter a random number")
arv1 = int(input())
print("Great! Now enter a second random number")
arv2 = int(input())
print(arv1, "+", arv2, "is", int(arv1 + arv2))
