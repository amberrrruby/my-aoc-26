from collections import defaultdict, deque


def part_1():
    lines = []
    with open("./d6-input.txt") as f:
    # with open("./test.txt") as f:
        lines = [line.rstrip('\n') for line in f.readlines()]

    adj_list = defaultdict(set)
    for line in lines:
        ps = line.split('-')
        pa = int(ps[0])
        pbs = [int(x) for x in ps[1].split(',')]

        for pb in pbs:
            adj_list[pa].add(pb)
            adj_list[pb].add(pa)

    while len(adj_list) > 1:
        peel_list = []
        for k, v in adj_list.items():
            if len(v) <= 3:
                peel_list.append(k)

        for to_peel in peel_list:
            for nb in adj_list[to_peel]:
                adj_list[nb].discard(to_peel)

            del adj_list[to_peel]

    print(adj_list)


"""
https://www.desmos.com/calculator/ghyu97kaq3

Overall approach:
- Manhattan distance contour graph for point (a, b) is
    |x - a| + |y - b| = D for a given distance D

- Find distance from 2026 to the 3 points.
- Try locating point 2026 with the 3 "circles". (Didn't converge)
- From the graph you can see that the set of solutions lie on THAT particular portion that goes like this: `/`
- So I thought "I should get another line that intersect it like this: `\\`"
- So I tried doing the same "circle trick", except from the left bottom corner.
- So I had to find the corners:
  - which meant finding the sides,
  - which meant locating the sides from given points,
  - which meant doing BFS from each point to the closest degree-3 point.
- After that, I just used Desmos to draw the square boundary and located the coordinates of 4 corners.
- Then I did another BFS to pin the identity of the 4 corners.
- Finally I did BFS from the 4 corners to point 2026 to get the shortest path length, and then used those to apply the "circle trick" on Desmos to get the intersection.

- I read x and y the other way round, and wasted 2 submissions. What a good day.
"""

def part_2():
    lines = []
    with open("./d6-input.txt") as f:
    # with open("./test.txt") as f:
        lines = [line.rstrip('\n') for line in f.readlines()]

    adj_list = defaultdict(set)
    for line in lines:
        ps = line.split('-')
        pa = int(ps[0])
        pbs = [int(x) for x in ps[1].split(',')]

        for pb in pbs:
            adj_list[pa].add(pb)
            adj_list[pb].add(pa)

    # 41 x 41 grid

    for target in [1, 2, 3]:
        # How many Cartesian steps from 2026 to _? (_ is 1, 2 or 3)
        queue = deque([(target, 0)])

        visited = set()
        visited.add(target) # just log the point, because from a fixed point to any given point, the distance will always be the same - shortest (BFS used so optimal path guaranteed)

        while queue:
            nd, dist = queue.popleft()
            if nd == 2026:
                print(f"2026 <--{dist}--> {target}")
                break

            for nb in adj_list[nd]:
                if nb not in visited:
                    visited.add(nb)
                    queue.append((nb, dist + 1))

    # 2026 <--24--> 1 (47, 30)
    # 2026 <--23--> 2 (29, 59)
    # 2026 <--28--> 3 (56, 35)

    # Closest distance to side.
    for target in [1, 2, 3]:
        queue = deque([(target, 0)])

        visited = set()
        visited.add(target) # just log the point, because from a fixed point to any given point, the distance will always be the same - shortest (BFS used so optimal path guaranteed)

        while queue:
            nd, dist = queue.popleft()
            if len(adj_list[nd]) <= 3:
                print(f"side ({nd}) <--{dist}--> {target}")
                break

            for nb in adj_list[nd]:
                if nb not in visited:
                    visited.add(nb)
                    queue.append((nb, dist + 1))

    # side (1185) <--4--> 1
    # side (354) <--7--> 2
    # side (1024) <--4--> 3
    # Deduced:
    # (41 points in between <=> coordinates differ by 41-1 = 40)
    #
    # 20, 66 +-----+ 60, 66
    #        |     |
    #        |  /  |
    #        | /   |
    # 20, 26 +-----+ 20, 66

    # Get the identity of the 4 corners.
    corners = 0
    while corners < 2:
        queue = deque([(1, 0)])

        visited = set()
        visited.add(1)

        while queue:
            nd, dist = queue.popleft()
            if len(adj_list[nd]) == 2:
                corners += 1
                print(f"corner {corners} - side ({nd}) <--{dist}--> {1}")
                if corners == 4:
                    break

            for nb in adj_list[nd]:
                if nb not in visited:
                    visited.add(nb)
                    queue.append((nb, dist + 1))

    # (60, 26): 1306
    # (20, 26): 71
    # (60, 66): 745
    # (20, 66): 1593
    for corner in [1306, 71, 745, 1593]:
        queue = deque([(corner, 0)])

        visited = set()
        visited.add(corner)

        while queue:
            nd, dist = queue.popleft()
            if nd == 2026:
                print(f"2026 <--{dist}--> {corner}")
                break

            for nb in adj_list[nd]:
                if nb not in visited:
                    visited.add(nb)
                    queue.append((nb, dist + 1))


def main():
    part_1()
    print("===========")
    part_2()


if __name__ == "__main__":
    main()
