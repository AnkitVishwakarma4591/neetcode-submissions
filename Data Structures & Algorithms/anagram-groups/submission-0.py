class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = {}

        for val in strs:
            m.setdefault("".join(sorted(val)), []).append(val)
        
        l = []

        for val in m.values():
            l.append(val)

        return l
        
        # print(m.items())