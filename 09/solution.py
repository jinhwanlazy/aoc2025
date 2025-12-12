from itertools import combinations


def readlines():
    while True:
        try:
            line = input()
            yield line
        except EOFError:
            break


def parse(lines):
    for line in lines:
        yield tuple(map(int, line.split(",")))


def area(t1, t2):
    return (abs(t1[0] - t2[0]) + 1) * (abs(t1[1] - t2[1]) + 1)


def solve_part1(data):
    return max(area(t1, t2) for t1, t2 in combinations(data, 2))


data = list(parse(readlines()))
print(solve_part1(data))


def solve_part2(data):
    xs = sorted(set(x for x, _ in data))
    ys = sorted(set(y for _, y in data))
    x_offset = {x: i for i, x in enumerate(xs)}
    y_offset = {y: i for i, y in enumerate(ys)}

    def compress(t):
        x, y = t
        return x_offset[x], y_offset[y]

    compressed = [compress(t) for t in data]

    def area(t1, t2):
        x1, y1 = xs[t1[0]], ys[t1[1]]
        x2, y2 = xs[t2[0]], ys[t2[1]]
        return (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)

    red_tiles = set(compressed)

    edge_tiles = set()
    edges = set()
    for t1, t2 in combinations(compressed, 2):
        if t1[0] == t2[0]:
            edges.add((t1, t2))
            for y in range(min(t1[1], t2[1]) + 1, max(t1[1], t2[1])):
                edge_tiles.add((t1[0], y))
        if t1[1] == t2[1]:
            edges.add((t1, t2))
            for x in range(min(t1[0], t2[0]) + 1, max(t1[0], t2[0])):
                edge_tiles.add((x, t1[1]))

    inner_tiles = set()
    for x in range(len(xs)):
        for y in range(len(ys)):
            t = (x, y)
            if t in red_tiles or t in edge_tiles:
                continue
            edges_on_left = set()
            for t1, t2 in edges:
                x1, y1 = t1
                x2, y2 = t2
                if x1 == x2 and min(y1, y2) <= y <= max(y1, y2) and x1 < x:
                    edges_on_left.add((t1, t2))
            cnt = len(edges_on_left)
            for e1, e2 in combinations(edges_on_left, 2):
                if max(e1[0][1], e1[1][1]) == min(e2[0][1], e2[1][1]):
                    cnt -= 1
                if min(e1[0][1], e1[1][1]) == max(e2[0][1], e2[1][1]):
                    cnt -= 1
            assert cnt >= 0
            if cnt % 2 == 1:
                inner_tiles.add(t)

    def is_valid_area(t1, t2):
        for x in range(min(t1[0], t2[0]), max(t1[0], t2[0]) + 1):
            for y in range(min(t1[1], t2[1]), max(t1[1], t2[1]) + 1):
                t = (x, y)
                if t not in red_tiles and t not in edge_tiles and t not in inner_tiles:
                    return False
        return True

    def draw():
        floor = [list("." * len(xs)) for _ in range(len(ys))]
        for i, x in enumerate(xs):
            for j, y in enumerate(ys):
                t = (i, j)
                if t in red_tiles:
                    floor[j][i] = "#"
                elif t in edge_tiles:
                    floor[j][i] = "X"
                elif t in inner_tiles:
                    floor[j][i] = "+"
        print("\n".join("".join(row) for row in floor))
    # draw()

    res = 0
    for t1, t2 in combinations(compressed, 2):
        if is_valid_area(t1, t2):
            res = max(res, area(t1, t2))
    return res


print(solve_part2(data))
