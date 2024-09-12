"""Inflation."""


def inflation(n: int, goal: int) -> int:
   result = n
   while result <= goal:
    if (goal / result == 2):
        result *= 2
        break
    length = len(str(result))
    if length == 4:
        result *= 2
    elif length == 3:
        result *= 3
    elif length == 2:
        result *= 4
    elif length == 1:
        result *= 5
    else:
        result *= 7
   print(result) 
    

if __name__ == '__main__':
    numbers = [10, 2, 800, 2, 39, 5]
    goals = [11, 1000, 79400, 5784, 3400, 10]
    i = 0
    for x in numbers:
        inflation(x, goals[i])
        i += 1
    