"""
py d1-py.py > OUT
"""

from collections import Counter

def main():
    # with open("./test.txt") as f:
    with open("./d1-input.txt") as f:
        nums = [int(line.rstrip('\n')) for line in f.readlines()]
        ctr = Counter(nums)

        m1, m2, m3, *_, l3, l2, l1 = ctr.most_common()
        # Very neat unpacking I read from Discord
        # from @RussellDash332

        print(f"Most frequent 3: {m1[0] * m2[0] * m3[0]}")
        print(f"Least frequent 3: {l1[0] * l2[0] * l3[0]}")

if __name__ == "__main__":
    main()
