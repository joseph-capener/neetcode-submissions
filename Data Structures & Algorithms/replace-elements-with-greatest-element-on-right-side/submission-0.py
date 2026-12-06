class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        # Array is a list of integers

        # Brute force approach would be to iterate through
        # the whole array every time to validate

        # As we iterate, replace all elements before with

        # What if we go backward?
        curr_max = -1
        for i in range(len(arr) - 1, -1, -1):
            x = arr[i]
            arr[i] = curr_max
            if x > curr_max:
                curr_max = x
              

        return arr