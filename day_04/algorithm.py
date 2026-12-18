def longest_unique_substring(s: str) -> int:
    seen = set()
    left = 0
    max_len = 0
    for a in s:
        while a in seen:
            seen.remove(s[left])
            left += 1

        seen.add(a)
        max_len = max(max_len, len(seen))
    return max_len
