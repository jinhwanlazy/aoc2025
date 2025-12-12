def readlines():
    while True:
        try:
            line = input()
            yield line
        except EOFError:
            break


def parse(lines):
    for col in zip(*(line.split() for line in lines)):
        values = list(map(int, col[:-1]))
        op = col[-1]
        yield values, op


def solve(values, op):
    # print(values, op)
    if op == "+":
        res = sum(values)
    elif op == "*":
        res = 1
        for v in values:
            res *= v
    else:
        raise ValueError("Unknown operation")
    return res


def parse_part2(lines):
    cols = map("".join, zip(*lines))
    op = None
    values = []
    for col in cols:
        if col.strip() == "":
            yield values, op
            values = []
        elif col[-1] in "+*":
            op = col[-1]
            v = int(col[:-1].strip())
            values.append(v)
        else:
            v = int(col.strip())
            values.append(v)
    yield values, op


lines = list(readlines())
ans = sum(solve(values, op) for values, op in parse(lines))
print(ans)

ans_part2 = sum(solve(values, op) for values, op in parse_part2(lines))
print(ans_part2)
