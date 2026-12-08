class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # I can create a hashmap to store information as I pass through nums

        # Then i can check the hasmap for the information i need.
        my_dict = {}

        for i in range(len(nums)):
            if nums[i] in my_dict:
                return [my_dict[nums[i]], i]
            my_dict[target-nums[i]] = i

        


        