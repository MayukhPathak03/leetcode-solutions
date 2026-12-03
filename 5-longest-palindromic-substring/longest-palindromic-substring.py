class Solution:
    def longestPalindrome(self, s: str) -> str:
        # # Lets make an O(n^3) masterpiece. Then I will try to make it more optimized.
        # ans = s[0]
        # if not s:
        #     return 0
        # for i in range(len(s)):
        #     j = i + 2
        #     while j <= len(s):
        #         store = s[i:j]
        #         if store == store[::-1] and len(store) > len(ans):
        #             ans = store
        #         j += 1
        # return ans

        # Looking for palindromes, starting from the centre to both sides
        # This will give O(n^2) time complexity
        max_len, start = 1, 0
        if not s:
            return 0
        if len(s) == 1:
            return s[0]
        
        def expand(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            # return the length of the longest possible palindrome
            # The palinfrome starts at left+1 and ends at right-1
            # So, the length of the palindrome = (right-1)-(left+1)-1
            return (right-left-1)
        
        for i in range(len(s)):
            len1 = expand(i,i) # To check the odd number palindrome
            len2 = expand(i,i+1) # To check the even number palindromes
            curr_len = max(len1, len2)
            if curr_len > max_len:
                max_len = curr_len
                start = i - (curr_len - 1)//2
        
        return s[start:start+max_len]