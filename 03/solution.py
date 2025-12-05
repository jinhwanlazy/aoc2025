def readlines():
    while True:
        try:
            line = input()
            yield line
        except EOFError:
            break


def solve1(line):
    i, l = max(enumerate(line[:-1]), key=lambda ij: (ij[1], -ij[0]))
    r = max(line[i + 1 :])
    return int(l + r)


def solve2(line):
    res = []
    for i in range(12):
        idx, d = max(
            enumerate(line[: -11 + i] if i < 11 else line),
            key=lambda ij: (ij[1], -ij[0]),
        )
        res.append(d)
        line = line[idx + 1 :]
        # print(line, idx, d, res)
    return int("".join(res))


lines = list(readlines())
print(sum(solve1(line) for line in lines))
print(sum(solve2(line) for line in lines))
