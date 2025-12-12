from collections import deque


def readlines():
    while True:
        try:
            line = input()
            yield line
        except EOFError:
            break


def parse(lines):
    for line in lines:
        target, *buttons, joltage = line.split()
        target_bitset = 0
        for i, c in enumerate(target[1:-1]):
            if c == "#":
                target_bitset |= 1 << i

        button_bitsets = []
        for button in buttons:
            button_bitset = 0
            for i in map(int, button[1:-1].split(",")):
                button_bitset |= 1 << i
            button_bitsets.append(button_bitset)

        yield target_bitset, button_bitsets


def solve(target, buttons):
    queue = deque()
    queue.append((0, 0))
    visited = set()
    while queue:
        current, dist = queue.popleft()
        if current == target:
            return dist
        for button in buttons:
            next_state = current ^ button
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, dist + 1))
    raise ValueError("No solution found")


def parse_part2(lines):
    def expand_button(length, button):
        res = [0] * length
        for b in button:
            res[b] = 1
        return tuple(res)

    for line in lines:
        _, *buttons, joltage = line.split()
        target_joltage = tuple(map(int, joltage[1:-1].split(",")))
        buttons = tuple(tuple(map(int, button[1:-1].split(","))) for button in buttons)
        yield target_joltage, buttons


def solve_part2(target_joltage, buttons):
    def apply_button(state, button):
        return tuple(s + (i in button) for i, s in enumerate(state))

    def valid(state):
        return all(s <= t for s, t in zip(state, target_joltage))

    buttons = sorted(buttons, key=len)

    stack = []
    stack.append((tuple(0 for _ in target_joltage), 0))
    visited = set()
    while stack:
        current, dist = stack.pop()
        if current == target_joltage:
            return dist
        for button in buttons:
            next_state = apply_button(current, button)
            if next_state not in visited and valid(next_state):
                visited.add(next_state)
                stack.append((next_state, dist + 1))
    raise ValueError("No solution found")


def solve_part2_pulp(target_joltage, buttons):
    import pulp

    prob = pulp.LpProblem("problem", pulp.LpMinimize)
    x = [
        pulp.LpVariable(f"x_{i}", lowBound=0, cat="Integer")
        for i in range(len(buttons))
    ]

    prob += pulp.lpSum(x), "objective"

    for i in range(len(target_joltage)):
        constraints = 0
        for j, button in enumerate(buttons):
            if i in button:
                constraints += x[j]
        prob += constraints == target_joltage[i], f"constraint_{i}"

    prob.solve(pulp.PULP_CBC_CMD(msg=0))  # msg=0 suppresses solver output

    if prob.status != pulp.LpStatusOptimal:
        raise ValueError("No solution found")

    total_presses = int(prob.objective.value())
    # button_presses = [int(x[i].value()) for i in range(len(buttons))]
    # print(total_presses, button_presses)
    return total_presses


lines = list(readlines())
print(sum(solve(*d) for d in parse(lines)))
print(sum(solve_part2_pulp(*d) for d in parse_part2(lines)))
