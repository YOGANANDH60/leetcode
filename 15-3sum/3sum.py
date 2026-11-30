class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n = len(nums)
            
        ans = []
        seen = set()
        for i in range(n):
            l = i+1
            r = n-1
            while l < r:
                if i != l and i != r and l != r:
                    total = nums[i] + nums[l] + nums[r]
                    if total == 0:
                        key = tuple(sorted([nums[i], nums[l], nums[r]]))
                        if key not in seen:
                            seen.add(key)
                            ans.append([nums[i],nums[l],nums[r]])
                        l += 1
                        r -= 1

                    elif total < 0:
                        l += 1

                    else:
                        r -= 1

        return ans