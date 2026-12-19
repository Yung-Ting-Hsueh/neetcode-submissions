class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) < 2:
            return False
        stack = []
        for char in s:
            if char in ['(', '{', '[']:
                stack.append(char)
            else:
                if len(stack) < 1:
                    return False
                pre_char = stack.pop()
                if char == ')' and pre_char != '(':
                    return False
                elif char == '}' and pre_char != '{':
                    return False
                elif char == ']' and pre_char != '[':
                    return False
        return len(stack) == 0

            