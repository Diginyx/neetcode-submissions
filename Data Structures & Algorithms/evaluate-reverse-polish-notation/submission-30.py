class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        res = 0
        if len(tokens) == 1:
            return int(tokens[0])
        for token in tokens:
            try:
                token = int(token)
                stack.append(token)
            except:
                pass
            if token == "+":
                if len(stack) > 0:
                    res = stack.pop() + stack.pop()
                    stack.append(res)
            if token == "-":
                if len(stack) > 0:
                    second, first = stack.pop(), stack.pop()
                    res = first - second
                    stack.append(res)
            if token == "*":
                if len(stack) > 0:
                    res = stack.pop() * stack.pop()
                    stack.append(res)
            if token == "/":
                if len(stack) > 0:
                    second, first = stack.pop(), stack.pop()
                    res = int(first / second)
                    stack.append(res)
        print(stack)
        return res