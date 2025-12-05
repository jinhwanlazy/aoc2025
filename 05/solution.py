def readlines():
    while True:
        try:
            line = input()
            yield line
        except EOFError:
            break


def parse(lines):
    ranges = []
    iids = []
    mode = 0
    for line in lines:
        if line.strip() == "":
            mode += 1
            continue
        if mode == 0:
            a, b = map(int, line.split("-"))
            ranges.append((a, b))
        else:
            iids.append(int(line))
    return ranges, iids


def solve1(ranges, iids):
    return sum(any(l <= i <= r for l, r in ranges) for i in iids)


def solve2(ranges):
    ranges.sort()
    grouped = []
    for l, r in ranges:
        if not grouped or grouped[-1][1] < l - 1:
            grouped.append([l, r])
        else:
            grouped[-1][1] = max(grouped[-1][1], r)
    res = sum(r - l + 1 for l, r in grouped)
    return res


ranges, iids = parse(readlines())
print(solve1(ranges, iids))
print(solve2(ranges))
