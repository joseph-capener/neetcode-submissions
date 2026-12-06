class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Keeping track of number of occurances, hashmap
        my_dict = {}
        for c in s:
            if c not in my_dict:
                my_dict[c] = 1
            else:
                my_dict[c] += 1

        for c in t:
            if c not in my_dict:
                return False
            else:
                my_dict[c] -= 1

                if my_dict[c] == 0:
                    del my_dict[c]

        return not my_dict