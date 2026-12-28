class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_max = nums[0]
        max_value = nums[0]

        for i in range(1,len(nums)):
            current_max = max(nums[i],current_max + nums[i])
            max_value = max(max_value,current_max)

        return max_value