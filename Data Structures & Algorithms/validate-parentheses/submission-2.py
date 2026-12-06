class Solution:
    def isValid(self, s: str) -> bool:
        # I got this question from Fortem

        # FiFo - Stack
        stack = []
        for c in s:
            # You can always add to the stack
            if c == "(" or c == "{" or c == "[":
                stack.append(c)

            # You can only remove from stack if close brace matches open brace
            if c == ")" or c == "}" or c == "]":
                if stack == []:
                    return False
                elif stack[-1] == "(" and c != ")":
                    return False
                elif stack[-1] == "{" and c != "}":
                    return False
                elif stack[-1] == "[" and c != "]":
                    return False
                else:
                    stack.pop()

        return True if stack == [] else False