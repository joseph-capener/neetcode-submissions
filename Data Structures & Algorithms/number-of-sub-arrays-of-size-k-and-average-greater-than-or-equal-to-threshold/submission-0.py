class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        
        L = 0
        running_sum = 0
        count = 0

        for R in range(len(arr)):
            if R - L >= k:
                # Remove leftmost element
                running_sum -= arr[L]
                L += 1
            running_sum += arr[R]

            if (R - L + 1 == k) and running_sum / k >= threshold:
                count += 1

        return count
