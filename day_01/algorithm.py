def first_unique_char(text: str) -> str | None:
    bag: dict[str, int] = {}
    for ch in text:
        bag[ch] = bag.get(ch, 0) + 1

    for key, value in bag.items():
        if value == 1:
            return key
    return None
