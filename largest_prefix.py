# Find the largest common prefix in the given array of strings


from typing import List


def longest_common_prefix(strs: List[str]) -> str:
    if not strs:
        return ""

    prefix = strs[0]

    for word in strs[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""

    return prefix


if __name__ == "__main__":
    tests = [
        ["flower", "flow", "flight"],
        ["dog", "racecar", "car"],
        ["interspecies", "interstellar", "interstate"],
        ["throne"],
        [],
        ["", "b"],
    ]
    for t in tests:
        print(f"strs={t!r:55} -> longest common prefix={longest_common_prefix(t)!r}")
