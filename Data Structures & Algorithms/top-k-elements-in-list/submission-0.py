import heapq
from collections import defaultdict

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
        myDict = defaultdict(int)
        for num in nums:
            myDict[num] += 1

        max_heap = []
        for key, value in myDict.items():
            max_heap.append((-value,key))


        heapq.heapify(max_heap) # O(N) operation
        ans = []
        for i in range(k):
            ans.append(heapq.heappop(max_heap)[1])

        return ans