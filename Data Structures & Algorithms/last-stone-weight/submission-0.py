class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # I could sort the array first in reverse order, then look at the first two indicies. However, when a new stone of weight y-x is created, then id need to resor/
        # I could use a heap, and do heap pop and heap push operations. Heap pop is O(logn), same with heap push. The initial creation of the heap is O(n)

        n = len(stones)
        stones = [-stone for stone in stones]
        heapq.heapify(stones)
        
        while n > 1:
            y = -heapq.heappop(stones)
            x = -heapq.heappop(stones)
            n -= 2

            if x < y:
                heapq.heappush(stones, -(y-x))
                n += 1

        if n == 1:
            return -heapq.heappop(stones)
        else:
            return 0

