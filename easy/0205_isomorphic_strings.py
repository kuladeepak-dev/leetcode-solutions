# time O(n)
# space O(n)
# approach - compare index groups

from collections import defaultdict
class SolutionComparingIndices:
    def isIsomorphic(self, s: str, t: str) -> bool:
        def create_dict(s):
            req_dict = defaultdict(list)
            for i, ch in enumerate(s):
                req_dict[ch].append(i)
            return req_dict
        di1 = create_dict(s)
        di2 = create_dict(t)
        return list(di1.values()) == list(di2.values())

# time O(n)
# space O(k) distinct chars
# approach - two maps
class SolutionTwoMaps:
    def isIsomorphic(self, s: str, t: str) -> bool:
        map_s = {} # s->t
        map_t = {} # t->s

        for a,b in zip(s, t):
            if a in map_s and map_s[a] != b:
                return False        
            if b in map_t and map_t[b] != a:
                return False
            map_s[a] = b
            map_t[b] = a
        
        return True
