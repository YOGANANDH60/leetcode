class Solution:
    def bestRotation(self, nums: list[int]) -> int:
        n = len(nums)
        change = [0] * n

        for i in range(n):
            low = (i - nums[i] + 1) % n
            high = (i + 1) % n

            change[low] -= 1
            change[high] += 1

            if low > high:
                change[0] -= 1

        score = sum(1 for i in range(n) if nums[i] <= i)

        max_score = score
        ans = 0

        for k in range(1, n):
            score += change[k]

            if score > max_score:
                max_score = score
                ans = k

        return ans