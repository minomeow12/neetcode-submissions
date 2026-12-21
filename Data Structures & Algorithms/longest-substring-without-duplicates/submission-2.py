class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        sett = set()
        leng = 0
        if len(s) == 0:
            return 0
            
        for r in range(len(s)):
            
            while s[r] in sett:
                leng = max(leng, len(sett))
                sett.remove(s[l])
                l += 1
            sett.add(s[r])
        return leng

