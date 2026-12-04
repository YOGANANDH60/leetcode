class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        maxlen = 0
        count = 0
        l = 0

        for r in range(len(nums)):
            if nums[r] == 0:
                count += 1

            while count >k:
                if nums[l] == 0:
                     count -=1
                l +=1

            if count <= k:
                c = r - l +1
                maxlen = max(maxlen, c)

        return maxlen