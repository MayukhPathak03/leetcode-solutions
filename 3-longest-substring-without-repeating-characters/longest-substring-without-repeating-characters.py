class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # # I will try using a sliding window at first
        # # This is using O(n^2) time complexity. So need to reduce that
        # ans = 0
        # if len(s) == 1:
        #     ans = 1
        #     return ans
        # for i in range(len(s)):
        #     tmp1, tmp2, cont = "", "", 0
        #     tmp1 += s[i]
        #     if i != (len(s) - 1):
        #         j = i + 1
        #         while j < len(s):
        #             if s[j] not in tmp1:
        #                 tmp1 += s[j]
        #                 j += 1
        #             else:
        #                 break
        #         cont = len(tmp1)
        #         if cont > ans:
        #             ans = cont
        # return ans

        # This is an optimized version of the sliding window
        # We add values from the right of the window, check for its length, and discard the leftmost element, if the new element is already seen (we continue removing the leftmost element)
        seen = set()
        left, count = 0, 0
        for right, char in enumerate(s):
            while char in seen:
                seen.remove(s[left])
                left += 1
            seen.add(char)
            if len(seen) > count:
                count = len(seen)
        return count