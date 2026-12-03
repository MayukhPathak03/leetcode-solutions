class Solution:
    def longestPalindrome(self, s: str) -> str:
        # Lets make an O(n^3) masterpiece. Then I will try to make it more optimized.
        ans = s[0]
        if not s:
            return 0
        for i in range(len(s)):
            j = i + 2
            while j <= len(s):
                store = s[i:j]
                if store == store[::-1] and len(store) > len(ans):
                    ans = store
                j += 1
        return ans