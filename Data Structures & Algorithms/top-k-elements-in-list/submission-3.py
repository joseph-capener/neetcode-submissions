import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #k most frequent ()

        # Answer always unique

        # Output returned in any order

        #One approach, iterate through nums, build hashmap

        #key: num, value:freq

        #But the hashmap doesn't keep track of order

        #nums isn't particularly large (10^4), so we may be able to compromise on timecomplexity

        #What about a heap? max or min heap? How to implement
        counts = Counter(nums) # O(n) time, O(d) space
            
        max_heap = [(-frequency,num) for num, frequency in counts.items()] # O(d) time complexity, O(d) space


        heapq.heapify(max_heap) # O(d) time complexity, inplace mod so same O(d) 
        
        return [heapq.heappop(max_heap)[1] for _ in range(k)]