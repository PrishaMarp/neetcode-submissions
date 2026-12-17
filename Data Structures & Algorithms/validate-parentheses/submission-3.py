class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {")": "(", "}": "{", "]": "["}

        for i in s:
            if i not in pairs:
                stack.append(i)
            else:
                if stack != []:
                    if stack[-1] != pairs[i]:
                        return False
                    else:
                        stack = stack[:-1]
                else:
                    return False
        if stack == []:
            return True
        else:
            return False

            
        