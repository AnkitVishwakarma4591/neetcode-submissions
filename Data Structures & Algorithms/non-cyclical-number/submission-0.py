class Solution:
    def isHappy(self, n: int) -> bool:
        
        while n != 1 and n != 4:
            ans = 0
            while n > 0:
                rem = n % 10
                ans += rem * rem
                n //= 10
            n = ans
            
        return n == 1