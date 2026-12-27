class Solution:
    def reverse(self, x: int) -> int:
        MAX = 2**31 - 1
        ans = 0
        isPos = x > 0
        x = abs(x)

        while x > 0:
            rem = x % 10
            if ans > MAX // 10:
                return 0
            if ans == MAX // 10:
                if isPos and rem > 7:
                    return 0
                if not isPos and rem > 8:
                    return 0
            ans = ans * 10 + rem
            x = x // 10

        return ans if isPos else -ans