def longest_consecutive(numbers: list[int]) -> int:
    seen: set[int] = set(numbers)
    longest = 0

    for number in seen:
        if number - 1 not in seen:
            running_long = 0
            while number in seen:
                running_long += 1
                number += 1
            longest = max(longest, running_long)
    return longest
