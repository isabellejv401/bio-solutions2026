# Round 1 2001
# Q1 Eenie Meenie Mainee Mo

# 1, 2, 3, 5, 6, 7

def solve(n, words):
    if n == 1: return 0
    return (solve(n-1, words) + words) % n


print(solve(int(input()), int(input())) + 1)
