from collections import defaultdict

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Iterate through s, and keep track of unique characters using a set

        # If a repeat is found, I need to reset the set after updating the new max
        # Instead of a full reset, just pop or remove character at the leftmost index
        # Or better yet, remove all characters left of the first occurance of repeat charcter

        # Instead of a set, we can use a dicitonary, with key character, and value index

        chars = defaultdict(int)
        L = ans = 0
        for R, c in enumerate(s):
            if c in chars and chars[c] >=L:
                L = chars[c] + 1
            chars[c] = R # Update index for c
            ans = max(ans, R-L+1)
        
        return ans
