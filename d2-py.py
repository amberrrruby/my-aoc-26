"""
py d2-py.py > OUT
"""

from collections import Counter

def part_1():
    # with open("./test.txt") as f:
    with open("./d2-input.txt") as f:
        line = [line.rstrip('\n') for line in f.readlines()][0]
        tape = "roygbvroygbv"
        ptr = 0
        acc = 0
        for ch in line:
            ptr += 1
            acc += 1
            while tape[ptr] != ch:
                ptr += 1
                acc += 1

            ptr = ptr % 6

        print(f"part 1: {acc}")


def part_2():
    # with open("./test.txt") as f:
    with open("./d2-input.txt") as f:
        l = [line.rstrip('\n') for line in f.readlines()][0]
        colors = list(l)
        colorToRank = {
            'r': 0, 'v': 1, 'b': 2,
            'g': 3, 'y': 4, 'o': 5
        }
        colors.sort(key = lambda elmt: colorToRank[elmt])
        curr_state = 'r'
        acc = 0
        distance = lambda x, y: 6 if x == y else (colorToRank[x] - colorToRank[y]) % 6
        for ch in colors:
            acc += distance(curr_state, ch)
            curr_state = ch

        print(f"part 2: {acc}")


def main():
    part_1()
    part_2()

if __name__ == "__main__":
    main()
