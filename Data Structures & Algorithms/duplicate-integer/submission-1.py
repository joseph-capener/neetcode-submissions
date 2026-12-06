class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Searching for duplicate, keep record if num has occured, hashmap

        nums_set = set()

        for num in nums:
            if num in nums_set:
                return True
            else:
                nums_set.add(num)
        return False