class Solution:
    def findEvenNumbers(self, digits: list[int]) -> list[int]:
        ans = set()
        n = len(digits)
        for i in range(n):
            for j in range(n):
                for k in range(n):
                    if i == j or i == k or j == k:
                        continue
                    sub = digits[i]*100 + digits[j] *10 +digits[k]
                    if sub % 2 == 0 and sub >= 100:
                        ans.add(sub)
        ans = list(ans)
        ans.sort()
        return ans
        