class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # Sorted array, fixed number (n) of elements: BUCKET SORT

        bucket = [0, 0, 0]

        for num in nums:
            bucket[num] += 1

        i = 0
        for b in range(len(bucket)):
            for _ in range(bucket[b]):
                nums[i] = b
                i += 1