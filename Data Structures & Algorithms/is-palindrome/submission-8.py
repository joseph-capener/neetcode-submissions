class Solution:
    def isPalindrome(self, s: str) -> bool:
        # We could simply reverse the string and return True if the new is the same as the original
        s_clean = "".join((c.lower()) for c in s if c.isalnum())
        return s_clean == s_clean[::-1]