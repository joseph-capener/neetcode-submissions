import math, heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # One approach, iterate through points and calculate distance, min

        # Since we are keeping track of more than 1 min, we need a sorted array
        # Might be able to sort in place

        # How to calculate distance
        distances = []
        for point in points:
            dist = (point[0]**2+point[1]**2)**0.5
            distances.append((dist, (point[0],point[1])))
        
        # distances.sort()
        
        # return [point for dist, point in distances[:k]]

        # Heap approach
        heapq.heapify(distances)

        return [heapq.heappop(distances)[1] for _ in range(k)]
        