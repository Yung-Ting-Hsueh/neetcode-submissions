class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        res = 0
        stack = []

        for token in tokens:
            if token in ['+', '-', '*', '/']:
                second = stack.pop()
                first = stack.pop()
                if token == '+':
                    stack.append(first + second)
                elif token == '-':
                    stack.append(first - second)
                elif token == '*':
                    stack.append(first * second)
                elif token == '/':
                    stack.append(int(first / second))
            else:
                stack.append(int(token))
        return stack.pop()
        