cases = input().strip().split(",")


def next_invalid_id(n_str):
    length = len(n_str)
    if length % 2 == 1:
        return ("1" + "0" * ((len(n_str) + 1) // 2 - 1)) * 2
    left, right = n_str[: length // 2], n_str[length // 2 :]
    if left == right:
        return n_str
    elif left > right:
        return left * 2
    return str(int(left) + 1) * 2


def prev_invalid_id(n_str):
    length = len(n_str)
    if length % 2 == 1:
        return "9" * (length - 1)
    left, right = n_str[: length // 2], n_str[length // 2 :]
    if left == right:
        return n_str
    elif left < right:
        return left * 2
    return str(int(left) - 1) * 2


def is_invalid(n_str):
    length = len(n_str)
    if length % 2 == 1:
        return False
    left, right = n_str[: length // 2], n_str[length // 2 :]
    return left == right


def sum_of_invalid_ids(start, end):
    assert is_invalid(start)
    assert is_invalid(end)
    start_left = int(start[: len(start) // 2])
    end_left = int(end[: len(end) // 2])
    if start_left > end_left:
        return 0
    invalid_ids = []
    for i in range(start_left, end_left + 1):
        invalid_id = int(str(i) * 2)
        invalid_ids.append(invalid_id)
    # print(start, end, invalid_ids)
    return sum(invalid_ids)


def solve1(case):
    if not case:
        return 0
    # print(case)
    start_str, end_str = case.split("-")
    start_str = next_invalid_id(start_str)
    end_str = prev_invalid_id(end_str)
    return sum_of_invalid_ids(start_str, end_str)


def is_invalid2(n_str):
    length = len(n_str)
    for chunk_size in range(1, length // 2 + 1):
        if length % chunk_size != 0:
            continue
        first_chunk = n_str[:chunk_size]
        for i in range(chunk_size, length, chunk_size):
            if n_str[i : i + chunk_size] != first_chunk:
                break
        else:
            return True
    return False


def solve2(case):
    if not case:
        return 0
    start, end = map(int, case.split("-"))
    invalid_ids = []
    for i in range(start, end + 1):
        if is_invalid2(str(i)):
            invalid_ids.append(i)
    # print(start, end, invalid_ids)
    return sum(invalid_ids)


print(sum(map(solve1, cases)))
print(sum(map(solve2, cases)))
