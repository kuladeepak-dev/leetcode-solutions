# time O(n)
# space O(n)

from collections import defaultdict
class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        def create_dict(s):
            req_dict = defaultdict(list)
            for i, ch in enumerate(s):
                req_dict[ch].append(i)
            return req_dict
        di1 = create_dict(s)
        di2 = create_dict(t)
        return list(di1.values()) == list(di2.values())
