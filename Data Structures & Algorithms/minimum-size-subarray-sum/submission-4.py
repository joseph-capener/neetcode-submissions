class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        # SLiding window approach (Subarray)

        # Move right pointer until sub array is >= target
        # Tehn move left pointer until sub array is < target
        # Any time a new minimum is found, update the min answer
        # Repeat till right pointer exceeds the last index.

        L = 0
        ans = len(nums) + 1
        total = 0

        for R in range(len(nums)):
            total += nums[R]
            while (L <= R) and (total >= target):
                ans = min(ans, R-L+1)
                total -= nums[L]
                L += 1

        return ans if ans < len(nums) + 1 else 0