class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        
        i = 0
        s1 = []
        s2 = []
        

        for i in range(len(s)):
            if s[i] == "#":
                if i == 0:
                    break
                else:
                    s1.pop()
            else:
                s1.append(s[i])
        
        i =0 
        for i in range(len(t)):
            if t[i] == "#":
                if t == 0:
                    break
                else:
                    s2.pop()
            else:
                s2.append(t[i])
        
        return s1 == s2
        


            
            
            
        

        
