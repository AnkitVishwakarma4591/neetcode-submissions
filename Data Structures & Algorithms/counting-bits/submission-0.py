class Solution:
    def countOne(self, n: int)->int:
        ans = 0
        while n > 0:
            rem = n % 2
            if rem == 1:
                ans += 1
            n //= 2
        return ans
    def countBits(self, n: int) -> List[int]:
        ans = []

        for i in range(n+1):
            ans.append(self.countOne(i))
        
        return ans