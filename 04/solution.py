def readlines():
    while True:
        try:
            line = input()
            yield line
        except EOFError:
            break


def step(lines):
    num_rows = len(lines)
    num_cols = len(lines[0])
    res = 0

    marked = list(map(list, lines))

    for i, row in enumerate(lines):
        for j, c in enumerate(row):
            if c != "@":
                continue
            count_neighbors = 0
            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:
                    if di == 0 and dj == 0:
                        continue
                    ii = i + di
                    jj = j + dj
                    if ii < 0 or ii >= num_rows or jj < 0 or jj >= num_cols:
                        continue
                    count_neighbors += lines[ii][jj] == "@"
            if count_neighbors < 4:
                res += 1
                marked[i][j] = "x"
    # print(f'Remove {res} roll of paper:')
    # print("\n".join("".join(row) for row in marked))
    return marked, res


def solve1(lines):
    return step(lines)[1]


def solve2(lines):
    total = 0
    while True:
        lines, cnt = step(lines)
        if cnt == 0:
            break
        total += cnt
    return total


lines = list(readlines())
print(solve1(lines))
print(solve2(lines))
