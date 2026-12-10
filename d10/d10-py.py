from collections import deque
from functools import reduce
import copy
import time
import heapq

dists_to_end = []

def dijkstra(
    map: list[list[str]],
    robot_start_row: int,
    robot_start_col: int,
    dest_row: int,
    dest_col: int,
) -> int:

    R, C = len(map), len(map[0])

    def can_move_to(r: int, c: int) -> bool:
        return 0 <= r < R and 0 <= c < C \
            and map[r][c] != '#'


    def manh(r: int, c: int) -> int:
        return abs(dest_row - r) + abs(dest_col - c)


    # steps_from_start, row, col
    pq = [(manh(1, 1), 0, robot_start_row, robot_start_col)]
    dist_to = [[2147483647] * C for _ in range(R)]

    while pq:
        _, steps, row, col = heapq.heappop(pq)
        if dist_to[row][col] < steps:
            continue

        if map[row][col] == 'S':
            print(f"solved bot! {steps}")
            return steps

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            ns, nr, nc = steps + 1, row + dr, col + dc
            if can_move_to(nr, nc) \
                and ns < dist_to[nr][nc]:
                dist_to[nr][nc] = ns
                heapq.heappush(pq, (manh(nr, nc), ns, nr, nc))


    raise RuntimeError("can't solve...?")


def transition(
    map: list[list[str]],
    robot_coords: list[tuple[int, int]],
    dr: int,
    dc: int
) -> list[tuple[int, int]]:
    return [
        (r, c) if map[nr := r + dr][nc := c + dc] == '#'
            else (nr, nc) for (r, c) in robot_coords
    ]


def no_change(
    robot_coords: list[tuple[int, int]],
    new_robot_coords: list[tuple[int, int]]
) -> bool:
    return all([
        r == nr and c == nc
            for (r, c), (nr, nc) in
                zip(robot_coords, new_robot_coords)
    ])


def all_done(
    map: list[list[str]],
    robot_coords: list[tuple[int, int]]
) -> bool:
    return all([
        map[r][c] == 'S'
            for r, c in robot_coords
    ])


def debug_state(
    map: list[list[str]],
    steps: int,
    coords_lst: list[tuple[int, int]]
):
    for r in range(len(map)):
        for c in range(len(map[0])):
            if (r, c) in coords_lst:
                print("R", end = '')
            else:
                print(map[r][c], end = '')
        print("")

    print(f"Steps: {steps}")


previous_time = 0

def fill_bfs_map(
    map: list[list[str]],
    map_index: int,
    dest_r: int,
    dest_c: int
):
    R, C = len(map), len(map[0])

    def can_move_to(r: int, c: int) -> bool:
        return 0 <= r < R and 0 <= c < C \
            and map[r][c] != '#'

    q = deque([(0, dest_r, dest_c)])
    visited = [[False] * len(map[0]) for _ in range(len(map))]
    dists_to_end[map_index][dest_r][dest_c] = 0

    while q:
        dist, r, c = q.popleft()
        if visited[r][c]:
            continue

        visited[r][c] = True

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nd, nr, nc = dist + 1, r + dr, c + dc

            if can_move_to(nr, nc) and not visited[nr][nc]:
                q.append((nd, nr, nc))
                # dists_to_end[map_index][nr][nc] = dist
                dists_to_end[map_index][nr][nc] = nd



def dijkstra_hard(
    map: list[list[str]],
    map_index: int,
    robot_starts_coords: list[tuple[int, int]],
    dest_coords: list[tuple[int, int]]
) -> int:

    R, C, nrbs = len(map), len(map[0]), len(robot_starts_coords)

    def can_move_to(r: int, c: int) -> bool:
        return 0 <= r < R and 0 <= c < C \
            and map[r][c] != '#'

    def heuristic_list(coords_lst: list[tuple[int, int]]) -> int:
        # return 0

        return max([
            dists_to_end[map_index][r][c] \
                for r, c in coords_lst
        ])
        # Thanks folks from NUS Hackers channel for the inspiration.

        # Previously tried Manhattan distance, not tight enough I figured.
        # return max([
        #     abs(dest_r - r) + abs(dest_c - c)
        #         for (r, c), (dest_r, dest_c) in zip(coords_lst, dest_coords)
        # ])


    # heuristic, instrs, coords
    pq = [(heuristic_list(robot_starts_coords), 0, robot_starts_coords)]

    # Since it doesn't map cleanly, we'll simply just use a dict.
    # <a hashable representation of the coordinates> -> smallest dist to state
    dist_to_state = {}

    def hash_coords(coords_lst: list[tuple[int, int]]) -> str:
        # return ";".join([
        #     str(r) + "," + str(c)
        #         for r, c in coords_lst
        # ])
        return reduce(
            lambda acc, elmt: acc * 10000 + elmt[0] * 100 + elmt[1],
            coords_lst,
            0
        )

    dist_to_state[hash_coords(robot_starts_coords)] = 0

    while pq:
        _, steps, coords_lst = heapq.heappop(pq)
        rep_coords_lst = hash_coords(coords_lst)

        # global previous_time
        # if time.time() - previous_time >= 1:
        #     print(f"cache size: {len(dist_to_state)}")
        #     print(f"queue size: {len(pq)}")
        #     previous_time = time.time()

        # debug_state(map, steps, coords_lst)

        if dist_to_state.get(rep_coords_lst, 2147483647) < steps:
            continue

        if all_done(map, coords_lst):
            return steps

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            ns = steps + 1
            new_coords_lst = transition(map, coords_lst, dr, dc)
            rep_new_coords_lst = hash_coords(new_coords_lst)

            if not no_change(coords_lst, new_coords_lst) \
                and ns < dist_to_state.get(rep_new_coords_lst, 2147483647):
                dist_to_state[rep_new_coords_lst] = ns
                heapq.heappush(pq, (ns + heuristic_list(new_coords_lst), ns, new_coords_lst))


    raise RuntimeError("can't solve...?")



def solve_map(map: list[list[str]]) -> int:
    # Observation: all robots start on the second row!
    robot_starting_coords = []
    dest_coords = []

    for col, ch in enumerate(map[1]):
        if ch == '@':
            robot_starting_coords.append((1, col))

    dest_row_idx = len(map) - 2
    for col, ch in enumerate(map[-2]):
        if ch == 'S':
            dest_coords.append((dest_row_idx, col))

    result = sum([dijkstra(map, r, c) for r, c in robot_starting_coords])
    print(f"solved map! {result}")
    return result


def solve_map_hard(map: list[list[str]], map_index: int) -> int:
    # Observation: all robots start on the second row!
    robot_starting_coords = []
    dest_coords = []
    dists_to_end.append([[0] * len(map[0]) for _ in range(len(map))])

    for col, ch in enumerate(map[1]):
        if ch == '@':
            robot_starting_coords.append((1, col))

    dest_row_idx = len(map) - 2
    for col, ch in enumerate(map[-2]):
        if ch == 'S':
            dest_coords.append((dest_row_idx, col))

    for dest_r, dest_c in dest_coords:
        fill_bfs_map(map, map_index, dest_r, dest_c)

    # print(dists_to_end[map_index])

    # global previous_time
    # previous_time = time.time()

    result = dijkstra_hard(map, map_index, robot_starting_coords, dest_coords)
    print(f"solved map! {result}")
    return result



def main():
    # with open("./test.txt") as f:
    with open("./d10-input.txt") as f:
        lines = [line.rstrip('\n') for line in f.readlines()]
        lines.append("")

        curr = []
        maps = []

        for line in lines:
            if len(line) == 0:
                maps.append(curr)
                curr = []
                continue
            curr.append(line)

        # Observation: each robot can always be mapped to one S from the start, as each robot's path to an S is always contained.
        # Hence start and end points are confirmed - just rip A*.

        print(
            reduce(
                lambda elmt, acc: elmt * acc,
                # [solve_map(map) for map in maps],
                [solve_map_hard(map, i) for i, map in enumerate(maps)],
                1
            )
        )



if __name__ == "__main__":
    main()
