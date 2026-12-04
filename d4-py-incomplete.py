from itertools import combinations, permutations

def part_1():
    # with open("test.txt") as f:
    with open("./d4-input.txt") as f:
        lines = [line.rstrip('\n') for line in f.readlines()]
        l = 0
        for line in lines:
            l = max(l, len(line))
            # print(line)

        print(len(lines)) # 3983
        print(l) # 8 LET'S GOOOOOO



def part_2():
    with open("test.txt") as f:
    # with open("./d4-input.txt") as f:
        lines = [line.rstrip('\n') for line in f.readlines()]
        print("hello")



def main():
    part_1()
    print("======")
    # part_2()

if __name__ == "__main__":
    main()
