def readlines():
    while True:
        try:
            line = input()
            yield line
        except EOFError:
            break


def solve(lines):
    prev = ""
    cnt = 0
    for line in lines:
        line = list(line)
        if not prev:
            prev = line
            continue

        for j, c in enumerate(line):
            if c == "." and prev[j] in ["|", "S"]:
                line[j] = "|"
            if c == "^" and prev[j] in ["|", "S"]:
                line[j - 1] = "|"
                line[j + 1] = "|"
                cnt += 1
        prev = line
        # print("".join(line))
    return cnt


def solve_part2(lines):
    prev = [int(c == "S") for c in lines[0]]
    for i, line in enumerate(lines):
        if i == 0:
            continue
        nxt = [0] * len(line)
        for j, c in enumerate(line):
            if c == ".":
                nxt[j] += prev[j]
            if c == "^":
                nxt[j - 1] += prev[j]
                nxt[j + 1] += prev[j]
        prev = nxt
        # print(nxt)
    return sum(prev)


lines = list(readlines())
print(solve(lines))
print(solve_part2(lines))
