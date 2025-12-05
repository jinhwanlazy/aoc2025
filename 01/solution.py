def readlines():
    while True:
        try:
            line = input()
            yield line
        except EOFError:
            break


cnt1 = 0
cnt2 = 0
cur = 50

for move in readlines():
    d, s = move[0], int(move[1:])
    if d == "L":
        nxt = cur - s
        cnt2 += (cur - 1) // 100 - (nxt - 1) // 100
    else:
        nxt = cur + s
        cnt2 += nxt // 100 - cur // 100
    cur = nxt % 100
    cnt1 += cur == 0

print(cnt1)
print(cnt2)
