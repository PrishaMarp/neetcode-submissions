class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens:
            if i not in "+-*/":
                stack.append(int(i))
            else:
                d1 = int(stack.pop())
                d2 = int(stack.pop())

                if i == "+":
                    stack.append(d1+d2)
                elif i == "-":
                    stack.append(d2-d1)
                elif i == "*":
                    stack.append(d1*d2)
                elif i == "/":
                    stack.append(int(d2/d1))
        return stack[0]
        