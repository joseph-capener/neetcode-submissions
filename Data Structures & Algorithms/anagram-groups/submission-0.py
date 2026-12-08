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
        
        counts = defaultdict(List)
        for s in strs:
            count = [0] * 26
            for c in s:
                for idx in range(len(alphabet)):
                    if alphabet[idx] == c:
                        count[idx] += 1
                        break

            key = tuple(count)

            if key not in counts:
                counts[key] = []

            counts[key].append(s)

        return list(counts.values())
                
                    

