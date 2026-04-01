
import itertools

# Digits 0-9
digits = range(10)

# Letters
letters = ('T','W','O','F','U','R')

for perm in itertools.permutations(digits, len(letters)):
    T, W, O, F, U, R = perm


    if T == 0 or F == 0:
        continue

    TWO  = 100*T + 10*W + O
    FOUR = 1000*F + 100*O + 10*U + R


    if TWO + TWO == FOUR:
        print("Solution Found:\n")
        print(f"T={T}, W={W}, O={O}, F={F}, U={U}, R={R}")
        print(f"\n{TWO} + {TWO} = {FOUR}")
        break
else:
    print("No solution found.")