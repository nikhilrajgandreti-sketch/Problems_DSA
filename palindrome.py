# Find whether the given string is a palindrome or not



def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1

    while left < right:
        if not s[left].isalnum():
            left += 1
            continue
        if not s[right].isalnum():
            right -= 1
            continue
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1

    return True


def is_strict_palindrome(s: str) -> bool:
    """Checks palindrome without ignoring case/non-alphanumeric characters."""
    return s == s[::-1]


if __name__ == "__main__":
    tests = [
        "A man, a plan, a canal: Panama",
        "race a car",
        " ",
        "",
        "0P",
        "Was it a car or a cat I saw?",
    ]
    for t in tests:
        print(f"s={t!r:35} -> is_palindrome={is_palindrome(t)}")
