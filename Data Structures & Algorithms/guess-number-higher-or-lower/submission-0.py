# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        # Binary search

        left = 1
        right = n

        while left <= right:
            pick = (left + right) // 2
            ans = guess(pick)

            if ans == 0:
                return pick
            elif ans == -1:
                right = pick - 1
            elif ans == 1:
                left = pick + 1