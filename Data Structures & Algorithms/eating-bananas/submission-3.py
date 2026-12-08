class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # piles: [1, 4, 2, 1, 0, 3] where each element represents a pile of bananas
        # h: total time to eat bananas in hours

        # k = b/h, must be integer
        
        # if a pile has <k bananas, you dont get to move to another pile

        # minimize k given constraints h: hours, num piles, num bananas in each pile

        # len(piles) must be <= h, and if so then there is always a value k that
        # can complete eating the bananas, and that value can be optimised to some
        # min k

        # For loop, 9 steps, checking 

        # What is the slowest rate
        # What insight could we get when sorting piles?
        # What insight do we get from the number of piles
        
        # if k is too large, then any speed greater than k is fast enough
        # if k is too small, then any speed less than k is too slow

        k_max = ans = max(piles) # O(N)
        k_min = 1



        while k_min <= k_max: # O(logm) where m is the value of max(piles)
            k_mid = k_min + (k_max - k_min) // 2
            
            total_hours = 0
            for p in piles: # O(N)
                total_hours += max((p + k_mid - 1) // k_mid,1)
            if total_hours > h: #Too Slow
                k_min = k_mid + 1
            elif total_hours <= h: #Fast Enough:
                ans = k_mid
                k_max = k_mid - 1

        return ans # O(N*logm)


