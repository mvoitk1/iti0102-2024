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
name = input()
print("Hello," " " + name + "!" + " " "Enter a random number")
num1 = int(input())
print("Great! Now enter a second random number")
num2 = int(input())
print(num1, "+", num2 , "is", int(num1 + num2))
