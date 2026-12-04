class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:

        l = 0
        r = len(nums) - 1

        while l < r:
            if nums[l] % 2 != 0 and nums[r]%2==0:
                nums[l],nums[r] = nums[r],nums[l]
                l +=1
                r -=1
                continue
            if nums[l] % 2 == 0:
                l +=1
            if nums[r] %2 !=0:
                r -=1
            

        return nums
        