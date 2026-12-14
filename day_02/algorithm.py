def two_sum(
    numbers: list[int],
    target: int,
) -> tuple[int, int] | None:
    seen: dict[int, int] = {}
    for index, n in enumerate(numbers):
        find_n = target - n
        if find_n in seen:
            return (seen[find_n], index)
        seen[n] = index
    return None
