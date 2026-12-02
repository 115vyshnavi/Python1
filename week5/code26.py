from itertools import permutations

n = 4
# [0, 1, 2, 3] yokka anni 24 combinations ni check chestunnam
for cols in permutations(range(n)):
    # Diagonal check: row - col and row + col values anni unique ga undali
    if len(set(r - c for r, c in enumerate(cols))) == n and \
       len(set(r + c for r, c in enumerate(cols))) == n:
        print("Solution columns:", cols)
