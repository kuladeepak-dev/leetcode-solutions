# time O(n)
# space O(1)
# approach
# pass 1: count each character's frequency in a dict
# pass 2: walk the string (not the dict) to keep original order,
#         return the first index where its frequency is 1

class Solution:
    def firstUniqChar(self, s: str) -> int:
        count = {}
        for ch in s:
            count[ch] = count.get(ch,0) + 1
        for i,ch in enumerate(s):
            if count[ch] == 1:
                return i
        return -1
