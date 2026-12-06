class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Searching for duplicate, keep record if num has occured, hashmap

        nums_dict = {}

        for num in nums:
            if num in nums_dict:
                return True
            else:
                nums_dict[num] = 1
        return False