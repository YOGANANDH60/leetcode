class Solution:
    def reverseWords(self, s: str) -> str:
        o = s.split()
        l = 0
        r = len(o)-1
        while l <r:
            o[l],o[r] = o[r],o[l]
            l+=1
            r-=1
        return " ".join(o)