# 2007 Round 1
# Q1 - Cards

# a) see below
# b) 1, 2, 7, 9, 10
# c) 28

from itertools import combinations 

L = input().split(' ')
for i in range(len(L)):
    L[i] = int(L[i])

def cards(L):
    points = 0

    # Checks for pairs 
    for i in range(len(L)):
        for j in range(i+1, len(L)):
            if L[i] == L[j]:
                points += 1

    # Checks all groups 
    groups = [list(combinations(L, r)) for r in range(2, len(L)+1)]
    for i in range(len(groups)):
        for j in range(len(groups[i])):
            count = 0
            for k in range(len(groups[i][j])):
                count += int(groups[i][j][k])

            if count == 15:
                points += 1

    return(points)

print(cards([1, 2, 7, 9, 10]))

''' Part C - code
from itertools import combinations_with_replacement

count = 0
for hand in combinations_with_replacement(range(1, 11), 5):
  if sum(hand) == 15 and all(hand.count(card) <= 4 for card in hand):
    count += 1

print(count)
'''
# Outputs 28

                    

