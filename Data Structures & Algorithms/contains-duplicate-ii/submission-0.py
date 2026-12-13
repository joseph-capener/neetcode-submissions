class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        # abs(i - j) means the window size
        # We could use a set to keep track of numbers in the window

        nums_set = set()
        L = 0
        
        for R in range(len(nums)):
            if R-L > k:
                nums_set.remove(nums[L])
                L += 1

            if nums[R] in nums_set:
                return True
            nums_set.add(nums[R])

        return False

