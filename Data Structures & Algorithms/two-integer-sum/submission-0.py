class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Two indices (Two Pointers?)

        # Or, target - j == i

        # How to iterate, for or while
        i = 0
        j = 1
        while i < len(nums) - 1:
            while j < len(nums):
                if nums[i] + nums[j] == target:
                    return [i, j]
                j += 1
            i += 1
            j = i + 1