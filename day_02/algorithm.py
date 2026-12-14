def two_sum(
    numbers: list[int],
    target: int,
) -> tuple[int, int] | None:
    seen = set()
    for index, n in enumerate(numbers):
        find_n = target - n
        if find_n in seen:
            return (numbers.index(find_n), index)
        seen.add(n)
