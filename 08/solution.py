from itertools import combinations


def readlines():
    while True:
        try:
            line = input()
            yield line
        except EOFError:
            break


def sq_dist(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2


def parse(lines):
    for line in lines:
        yield tuple(map(int, line.split(",")))


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))

    def find(self, u):
        if self.parent[u] != u:
            self.parent[u] = self.find(self.parent[u])
        return self.parent[u]

    def union(self, u, v):
        self.parent[self.find(u)] = self.find(v)


def solve(boxes, pairs):
    uf = UnionFind(len(boxes))
    cnt = 10 if (len(boxes) == 20) else 1000
    for i, j in pairs[:cnt]:
        if uf.find(i) != uf.find(j):
            uf.union(i, j)
    counts = [0] * len(boxes)
    for i in range(len(boxes)):
        counts[uf.find(i)] += 1
    counts.sort()
    res = counts[-3] * counts[-2] * counts[-1]
    return res


def is_uniform(uf):
    return len(set(uf.find(i) for i in range(len(uf.parent)))) == 1


def solve_part2(boxes, pairs):
    uf = UnionFind(len(boxes))
    for i, j in pairs:
        if uf.find(i) != uf.find(j):
            uf.union(i, j)
        if is_uniform(uf):
            return boxes[i][0] * boxes[j][0]
    raise ValueError("No solution found")


boxes = list(parse(readlines()))
pairs = list(combinations(range(len(boxes)), 2))
pairs.sort(key=lambda p: sq_dist(boxes[p[0]], boxes[p[1]]))

print(solve(boxes, pairs))
print(solve_part2(boxes, pairs))
