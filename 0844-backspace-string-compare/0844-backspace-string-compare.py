class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def bro(string):
            stack = []
            for ch in string:
                if ch != '#':
                    stack.append(ch)
                elif stack:
                    stack.pop()
            return stack
        return bro(s) == bro(t)
        