class Solution:
    def maxArea(self, height: list[int]) -> int:
        res = 0
        # index_set = set(enumerate(height))
        l, r = 0, len(height)-1
        while l < r:
            temp = min(height[l], height[r]) * (r-l)
            res = max(res, temp)
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return res