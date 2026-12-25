class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
    
        result = []

        if len(p) > len(s):
            return result
        
        i = 0
        p_map = {}
        for i in range(len(p)):
            p_map[p[i]] = p_map.get(p[i], 0) + 1
        
        r = 0
        l = 0
  
        window = {}
        for r in range(len(s)):
            window[s[r]] = window.get(s[r], 0) + 1

            if r-l +1 > len(p):
                window[s[l]] -= 1
                
                if window[s[l]] == 0:
                    del window[s[l]]
                l += 1
            if window == p_map:
                result.append(l)
            
        return result


            
        

        
            
        


        
