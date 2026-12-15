# Find the largest substring without duplicates in a given string



from typing import Tuple


def length_of_longest_substring(s: str) -> int:
    last_seen = {}
    left = 0
    best = 0

    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        best = max(best, right - left + 1)

    return best


def longest_substring_without_repeating(s: str) -> Tuple[int, str]:
    """Same as above but also returns the actual longest substring found."""
    last_seen = {}
    left = 0
    best_len = 0
    best_start = 0

    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        if right - left + 1 > best_len:
            best_len = right - left + 1
            best_start = left

    return best_len, s[best_start:best_start + best_len]


if __name__ == "__main__":
    tests = ["abcabcbb", "bbbbb", "pwwkew", "", " ", "dvdf", "tmmzuxt"]
    for t in tests:
        length, substr = longest_substring_without_repeating(t)
        print(f"s={t!r:12} -> length={length}, substring={substr!r}")
