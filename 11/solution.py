from functools import lru_cache


def readlines():
    while True:
        try:
            line = input()
            yield line
        except EOFError:
            break


def parse(lines):
    reverse_edges = {}
    for line in lines:
        src, dsts = line.split(": ")
        for dst in dsts.split():
            reverse_edges.setdefault(dst, []).append(src)
    return reverse_edges


graph = parse(readlines())


@lru_cache(None)
def dp(src, dst):
    if src == dst:
        return 1
    return sum(dp(src, prev) for prev in graph.get(dst, []))


def solve():
    return dp("you", "out")


def solve_part2():
    ans = dp("svr", "fft") * dp("fft", "dac") * dp("dac", "out")
    ans += dp("svr", "dac") * dp("dac", "fft") * dp("fft", "out")
    return ans


print(solve())
print(solve_part2())
