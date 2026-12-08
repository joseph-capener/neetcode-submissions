class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Nested for loops would be O(n^2)

        # What about prefix product?
        n = len(nums)
        ans = [1]*n

        prefix = 1
        for i in range(n):
            ans[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for i in range(n-1,-1,-1):
            ans[i] *= suffix
            suffix *= nums[i]

        return ans

        # How to handle zeros?
        # What if we do a zero count, if two zeros, all are zero
        # if one zero, prod of everything before and after can be used (just multiply by 1 so as not to change the preceeding and post prods)




        # prod = 1
        # zero_count = 0
        # for num in nums:
        #     if num == 0:
        #         zero_count +=1 
        #     prod *= num

        # ans = []
        # if zero_count > 1:
        #     ans = [0]*len(nums)
        # elif zero_count == 1:
        #     for num in nums:
        #         if num != 0:
        #             ans.append(num)
        #         else:
        #             ans.append(0)
        # else:
        #     for num in nums:
        #         ans.append(prod // num)

        # return ans