class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        # The result is an array that has two sub arrays that are duplicates of one another (nums)

        #[0,1,2,3]
        #[0,1,2,3,0,1,2,3]

        return nums + nums