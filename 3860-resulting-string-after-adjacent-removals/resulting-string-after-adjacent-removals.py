class Solution:
    def resultingString(self, s: str) -> str:

        stack = [s[0]]
        for i in range(1,len(s)):
            if stack:
                d = (ord(stack[-1]) - ord(s[i]) + 13) % 26 - 13
                if d == 1 or d == -1:
                    stack.pop()
                else:
                    stack.append(s[i])
            else:
                stack.append(s[i])
        return "".join(stack)
                
        