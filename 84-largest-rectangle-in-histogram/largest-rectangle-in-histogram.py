class Solution(object):
    def largestRectangleArea(self, heights):
        """
        :type heights: List[int]
        :rtype: int
        """
        stack = []
        ans = 0
        n = len(heights)

        for i in range(n+1):
            curh = heights[i] if i<n else 0
            while stack and heights[stack[-1]] >=curh:
                h = heights[stack.pop()]
                l = stack[-1] if stack else -1
                width = i - l -1
                ans = max(ans,h*width)
            stack.append(i)
        return ans


        