from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Define anagrams
            # Everycharacter in str1 must have a match in str2
            # Could use a hashmap with counts for each c?
        # ans List[List[str]]
        # [[sublist1],[sublist2]]

        # Characteristics of the sublist

        # List(Dict(key: str,value: int)))
        
        # Check if

        #sublists(subarrays) -> two pointer, prefix

        # If I add all the chars in the str,

        alphabet = "abcdefghijklmnopqrstuvwxyz"
        
        counts = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord("a")] += 1

            key = tuple(count)

            counts[key].append(s)

        return list(counts.values())
                
                    

