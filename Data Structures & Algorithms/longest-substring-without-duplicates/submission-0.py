class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:     
        l = 0
        r = 0
        longest = 0
        sett = set()
        while r < len(s):
            while s[r] in sett:
                sett.remove(s[l])
                l += 1
            sett.add(s[r])
            longest = max(longest, len(sett))
            r += 1
        return longest
