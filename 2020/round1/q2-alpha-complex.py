# 2020 Round 1
# Question 2 
# Alpha complex 

'''
many connected rooms
unique letter identification for a room
spy keeps track if odd/even number of visits per room
record whether left through an exit even/odd number of times

rules:
- visited odd number of times -> choose exit marked with first alphabetical letter
- visited even number of times -> find first exit alphabetically that they have left through an odd number of times
  - if it is last, leave
  - if it isnt last, leave next exit alphabetically

secret plan has connections between rooms
spy constructs a map

'''

ALPHA = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
s = input().split(' ')
plan = s[0]
p = int(s[1])
q = int(s[2])

def alpha_complex(plan, p, q):
    connections = {}
    chosen = set()

    # plan to map 
    rooms = list(ALPHA[:len(plan)+2]) # all possible rooms

    for i in range(len(rooms)):
        connections[rooms[i]] = []

    i = 0
    while len(plan) > 0:
        if rooms[i] not in plan and rooms[i] not in chosen:
            connections[rooms[i]].append(plan[0])
            connections[plan[0]].append(rooms[i])
            chosen.add(rooms[i])

            plan = plan[1:]
            i = 0
        else:
            i += 1

    # unchosen last two

    unchosen = []
    for i in range(len(rooms)):
        if rooms[i] not in chosen:
            unchosen.append(rooms[i])

    connections[unchosen[0]].append(unchosen[1])
    connections[unchosen[1]].append(unchosen[0])

    for room in rooms:
        connections[room].sort()


    # find new position of spy, starts room a
    visited = {}
    for room in rooms:
        visited[room] = 0

    exit_parity = {}
    for room in rooms: 
        exit_parity[room] = {}

        for connected_room in connections[room]:
            exit_parity[room][connected_room] = 0

    spy_pos = 'A'
    visited[spy_pos] += 1

    positions = []

    for move in range(1, q+1):

        if visited[spy_pos]%2 == 1:
            next_room = connections[spy_pos][0]

        else:
            for i in range(len(connections[spy_pos])):
                connected_room = connections[spy_pos][i]

                if exit_parity[spy_pos][connected_room] % 2 == 1:

                    if i == len(connections[spy_pos]) - 1:
                        next_room = connected_room
                    else:
                        next_room = connections[spy_pos][i + 1]

                    break
        exit_parity[spy_pos][next_room] += 1

        # Move the spy
        spy_pos = next_room
        visited[spy_pos] += 1

        if move == p or move == q:
            positions.append(spy_pos)

    for room in rooms:
        print("".join(connections[room]))

    print("".join(positions))


alpha_complex(plan, p, q)
