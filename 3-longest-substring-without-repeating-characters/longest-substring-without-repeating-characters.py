class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # I will try using a sliding window at first
        ans = 0
        if len(s) == 1:
            ans = 1
            return ans
        for i in range(len(s)):
            tmp1, tmp2, cont = "", "", 0
            tmp1 += s[i]
            if i != (len(s) - 1):
                j = i + 1
                while j < len(s):
                    if s[j] not in tmp1:
                        tmp1 += s[j]
                        j += 1
                    else:
                        break
                cont = len(tmp1)
                if cont > ans:
                    ans = cont
        return ans
                