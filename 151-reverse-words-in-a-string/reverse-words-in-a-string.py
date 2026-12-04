class Solution:
    def reverseWords(self, s: str) -> str:
        o = s.split()
        return " ".join(o[::-1])