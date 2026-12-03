class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        m = {}

        for i, val in enumerate(nums):
            seen = target - val

            if seen in m:
                return [m[seen], i]
            m[val] = i
        return []