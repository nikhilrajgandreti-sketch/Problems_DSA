# Find the largest palindrome substring in a given string



def longest_palindromic_substring(s: str) -> str:
    if not s:
        return ""

    start, end = 0, 0

    def expand_around_center(left: int, right: int) -> int:
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        # length of the palindrome found
        return right - left - 1

    for i in range(len(s)):
        len_odd = expand_around_center(i, i)
        len_even = expand_around_center(i, i + 1)
        longest = max(len_odd, len_even)

        if longest > end - start + 1:
            start = i - (longest - 1) // 2
            end = i + longest // 2

    return s[start:end + 1]


if __name__ == "__main__":
    tests = ["babad", "cbbd", "a", "ac", "forgeeksskeegfor", "", "aaaa"]
    for t in tests:
        print(f"s={t!r:20} -> longest palindrome={longest_palindromic_substring(t)!r}")
