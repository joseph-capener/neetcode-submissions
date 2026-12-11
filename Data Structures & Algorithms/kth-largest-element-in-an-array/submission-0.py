import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # To avoid sorting we can just do heapify? Unless that counts as a sort?
        nums = [-num for num in nums]
        heapq.heapify(nums)

        for _ in range(k-1):
            heapq.heappop(nums)

        return -nums[0]