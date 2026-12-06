class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        # nums: an array of integers
        # val: an integer
        # modify nums in-place
        # return k: num elements != val

        # resulting nums array must have first k elements not equal to val
        


        k = 0 # Shoule we init at 0 or at len(nums)

        # Since nums only matters at the beginning, im free to overrite nums from the begining as I find elements != val

        # Cant modify nums while iterating over nums explicitly
        length = len(nums)
        for i in range(length):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1

        return k