class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # Keep track of a running max

        ans = 0
        counter = 0
        for num in nums:
            if num == 0:
                #determine max
                ans = max(ans, counter)
                # Reset counter
                counter = 0
            else:
                # Increment counter
                counter += 1
        ans = max(ans, counter)
        return ans