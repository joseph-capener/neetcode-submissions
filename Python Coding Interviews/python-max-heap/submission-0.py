import heapq
from typing import List


def get_reverse_sorted(nums: List[int]) -> List[int]:
    reverse_sorted_nums = [-num for num in nums]
    heapq.heapify(reverse_sorted_nums)
    ans = []
    for i in range(len(reverse_sorted_nums)):
        ans.append(-heapq.heappop(reverse_sorted_nums))

    return ans





# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
