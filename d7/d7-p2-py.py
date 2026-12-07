import sympy as sp
from collections import defaultdict

SET = 0
BETWEEN = 1
OFFSET = 2

def main():
    lines = []
    with open("./d7-input.txt") as f:
    # with open("./test.txt") as f:
        lines = [line.rstrip('\n') for line in f.readlines()]

    # First extract all the points, give them an index each.
    point_to_id = {}
    id_to_point = {}
    global_id = [0]
    ops = []

    # All below are Map (String -> Set Int)
    aliases = defaultdict(set)

    def register_point(p: str, global_id: [int]) -> int:
        point_id = point_to_id.get(p)
        if point_id is None:
            point_id = global_id[0]
            global_id[0] += 1
            point_to_id[p] = point_id
            id_to_point[point_id] = p
        return point_id


    for line in lines:
        pa, rest = line.split(" is ")
        pa_id = register_point(pa, global_id)

        if rest[0] == 'a':
            # "at ..."
            _, coords = rest.split("at ")
            x, y = coords.split(',')
            x, y = int(x), int(y)

            ops.append((pa_id, (SET, x, y, 0)))

            aliases[coords].add(pa_id)

        elif rest[0] == 'b':
            # "between ..."
            _, pbpc = rest.split("between ")
            pb, pc = pbpc.split(" and ")

            pb_id = register_point(pb, global_id)
            pc_id = register_point(pc, global_id)

            ops.append((pa_id, (BETWEEN, pb_id, pc_id, 0)))

            pbpc_key = pb + "," + pc if pb < pc else pc + "," + pb
            aliases[pbpc_key].add(pa_id)
            aliases[pa + "," + pc].add(pb_id)
            aliases[pa + "," + pb].add(pc_id)

        else:
            # "???,??? from ..."
            offset, pb = rest.split(" from ")
            ox, oy = offset.split(',')
            ox, oy = int(ox), int(oy)

            pb_id = register_point(pb, global_id)

            ops.append((pa_id, (OFFSET, ox, oy, pb_id)))

            aliases[rest].add(pa_id)
            front, _ = line.split(" from ")
            aliases[front].add(pb_id)


    # print(point_to_id["X"]) # 582
    # print(global_id[0]) # 894


    symbols_x = sp.symbols(f"x0:{global_id[0]}")
    symbols_y = sp.symbols(f"y0:{global_id[0]}")
    eqs_x = []
    eqs_y = []

    for op in ops:
        pa_id, inst = op
        if inst[0] == SET:
            _, x, y, _ = inst
            eqs_x.append(symbols_x[pa_id] - x)
            eqs_y.append(symbols_y[pa_id] - y)

        elif inst[0] == BETWEEN:
            _, pb_id, pc_id, _ = inst
            eqs_x.append(2 * symbols_x[pa_id] - symbols_x[pb_id] - symbols_x[pc_id])
            eqs_y.append(2 * symbols_y[pa_id] - symbols_y[pb_id] - symbols_y[pc_id])

        elif inst[0] == OFFSET:
            _, dx, dy, pb_id = inst
            eqs_x.append(symbols_x[pa_id] - symbols_x[pb_id] - dx)
            eqs_y.append(symbols_y[pa_id] - symbols_y[pb_id] - dy)

        else:
            raise ValueError("unknown instruction")


    for _, v in aliases.items():
        if len(v) == 1:
            continue
        elif len(v) == 2:
            lst = list(v)
            eqs_x.append(symbols_x[lst[0]] - symbols_x[lst[1]])
            eqs_y.append(symbols_y[lst[0]] - symbols_y[lst[1]])
        elif len(v) == 3:
            lst = list(v)
            eqs_x.append(symbols_x[lst[0]] - symbols_x[lst[1]])
            eqs_y.append(symbols_y[lst[0]] - symbols_y[lst[1]])
            eqs_x.append(symbols_x[lst[0]] - symbols_x[lst[2]])
            eqs_y.append(symbols_y[lst[0]] - symbols_y[lst[2]])
        else:
            raise ValueError("erm set size not expected?")


    solution_x = sp.linsolve(eqs_x, symbols_x)
    solution_x = next(iter(solution_x))
    solution_y = sp.linsolve(eqs_y, symbols_y)
    solution_y = next(iter(solution_y))
    print(f"x = {solution_x[point_to_id["X"]]}")
    print(f"y = {solution_y[point_to_id["X"]]}")


if __name__ == "__main__":
    main()
