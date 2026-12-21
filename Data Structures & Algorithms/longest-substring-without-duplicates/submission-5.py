class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        sett = set()
        leng = 0
        if len(s) == 1:
            return 1

        for r in range(len(s)):
            while s[r] in sett: 
                leng = max(leng, len(sett))
                sett.remove(s[l])
                l += 1
            sett.add(s[r])
            leng = max(leng, len(sett))

        return leng

