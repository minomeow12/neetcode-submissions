class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2 != 0:
            return False
        if len(s) == 0:
            return False
        stack = []
        i = 0
        key = {")":"(", "}":"{", "]":"["}
        while i < len(s):
            
            if s[i] in ["[", "{", "("]:
                stack.append(s[i])
            if s[i] in ["]", "}", ")"]:
                if len(stack) == 0:
                    return False
                if stack[-1] != key[s[i]]:
                    return False
                stack.pop(-1)
            i += 1
        return len(stack) == 0
