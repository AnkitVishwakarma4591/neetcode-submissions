class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        l1 = "".join(sorted(s))
        l2 = "".join(sorted(t))
        
        if l1 == l2:
            return True
        return False