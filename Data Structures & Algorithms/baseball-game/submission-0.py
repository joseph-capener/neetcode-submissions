class Solution:
    def calPoints(self, operations: List[str]) -> int:
        # ["1","2",+","3",D","C"]
        # As we iterate through operations

        # All operations are valid, so we dont need to be strict with edge cases

        # If we can invalidate a previous score we need to be able to keep track of the previous score
        # What if "C" is called twice in a row? We need to keep a record of all previous scores, or ensure every operation is reverseable
        scores = []       

        for op in operations:
            if op == "+":
                # Sum two previous scores
                scores.append(scores[-1]+scores[-2])
            elif op == "D":
                # Append new score 2x the previous score
                scores.append(scores[-1]*2)
            elif op == "C":
                # Invalidate previous score
                scores.pop()
            else:
                scores.append(int(op)) # Determine if we should convert to int here or later

        return sum(scores)