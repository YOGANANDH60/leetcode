class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        i = 0
        r = len(s)-1

        while i < r:
            if not s[i].isalnum():
                i +=1
                continue
            if not s[r].isalnum():
                r-=1
                continue
            if s[i] != s[r]:
                return False
            i +=1
            r -=1
        return True