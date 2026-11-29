# time O(n*m)
# space O(1)


class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        first = min(strs, key = len)
        for i in range(len(first)):
            for other in strs:
                if other == first:
                    continue
                if first[i] != other[i]:
                    return first[:i]
        return first
