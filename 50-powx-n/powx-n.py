class Solution:
    def myPow(self, x: float, n: int) -> float:

        negative = n < 0
        n = abs(n)

        ans = 1.0

        while n > 0:

            if n % 2 == 1:
                ans = ans * x

            x = x * x
            n = n // 2

        if negative:
            return 1 / ans

        return ans