class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # Sorted, so if there are duplicates they will be adjacent
        L = 0
        R = 1

        # We increment R until duplicate found, then set L
        # and continue to increment R until past the duplicate
        while R < len(nums):
            if nums[R] != nums[L]:
                L += 1
                nums[L] = nums[R]
            R += 1

        return L + 1