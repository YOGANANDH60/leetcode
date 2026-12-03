from collections import Counter
class Solution:
    def findEvenNumbers(self, digits: list[int]) -> list[int]:
        counts = Counter(digits)
        ans = []

        for num in range(100, 1000, 2):  
            d1, d2, d3 = num // 100, (num // 10) % 10, num % 10
            num_counts = Counter([d1, d2, d3])

            if all(counts[d] >= count for d, count in num_counts.items()):
                ans.append(num)

        return ans
            