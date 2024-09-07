"""EX01 ATM."""

"""
Create a machine that dispenses money using 1€, 5€, 10€, 20€, 50€ and 100€ banknotes.

Given the sum, one must print out how many banknotes does it take to cover the sum. Task is to cover the sum with as little
banknotes as possible.

Example
The sum is 72€
We use four banknotes to cover it. The banknotes are 20€, 50€, 1€ and 1€.
"""

amount = int(input("Enter a sum: "))
sada = amount // 100
sada1 = amount % 100
viiskumend = sada1 // 50
viiskumend1 = sada1 % 50
kakskumend = viiskumend1 // 20
kakskumend1 = viiskumend1 % 20
kumme = kakskumend1 // 10
kumme1 = kakskumend1 % 10
viis = kumme1 // 5
viis1 = kumme1 % 5
uks = viis1 // 1
uks1 = viis1 % 1
banknotes = sada + viiskumend + kakskumend + kumme + viis + uks
print("amount of banknotes needed:", sada * '100€, ', viiskumend * '50€, ', kakskumend * '20€, ', kumme * '10€, ', viis * '5€, ', uks * '1€, ' ".")
print(f"We use {banknotes} banknotes to cover it.")
