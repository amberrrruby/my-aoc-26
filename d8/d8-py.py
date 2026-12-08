from math import ceil, sqrt, isqrt

# SEED = "abcde"
# PASSWORD_START = 60
# PASSWORD_LENGTH = 8
# SEEDLEN = 5

SEED = "rvjqnghc"
PASSWORD_START = 1239
PASSWORD_LENGTH = 16
SEEDLEN = 8
terminate = PASSWORD_START + PASSWORD_LENGTH

def part_1():
    str = SEED
    it = 1
    ptr = 0

    while len(str) < terminate:
        scan_last, scan_ptr = ptr, ptr + it - 1
        while scan_last <= scan_ptr:
            str += str[scan_ptr]
            scan_ptr -= 1

        # print(str)
        ptr += 1
        it += 1

    print(str[PASSWORD_START-1:terminate-1])


THE_BIG_NUMBER = 100000000000000 + PASSWORD_START

it_rhs = lambda i, n: (1 + isqrt(1 - 8 * SEEDLEN - 8 * i + 8 * n)) // 2
i_rhs = lambda n: (-1 + ceil(sqrt(1 - 8 * SEEDLEN + 8 * n))) // 2
# i = (-1 + round up sqrt (1 - 8 * SEEDLEN + 8n)) /2
expr = lambda i, n: 1 - 8 * SEEDLEN - 8 * i + 8 * n
is_odd_square = lambda x: x >= 0 and (sqrtx := isqrt(x) ** 2) == x and sqrtx % 2 == 1

def solve(large):
    if large <= len(SEED):
        return large

    n = large
    for i in range(1, i_rhs(n) + 1):
        if is_odd_square(expr(i, n)):
            it = it_rhs(i, n)
            n = 2 * it - i

            if (result := solve(n)) is not None:
                return result

    return None

def part_2():
    result = ""

    # Me when I forget to swap this out:
    # for i in range(PASSWORD_START, terminate):
    for i in range(THE_BIG_NUMBER, THE_BIG_NUMBER + PASSWORD_LENGTH):
        # print(i)
        print(solve(i) - 1)
        result += SEED[solve(i) - 1]

    print(result)


def main():
    # part_1()
    print("===========")
    # check = "12345678132543765418765231876452318773452318567345231"
    #
    # for i in range(len(check)):
    #     assert part_2(i + 1) == int(check[i])
    #
    # print("ok!")

    # print(part_2(THE_BIG_NUMBER))
    # print("should be 5")

    part_2()


if __name__ == "__main__":
    main()
