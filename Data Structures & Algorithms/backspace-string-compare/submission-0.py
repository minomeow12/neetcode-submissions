class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        
        i = 0
        s1 = []
        s2 = []
        
        if s[0] == "#":
            s = ""
        elif t[0] == "#":
            t = ""

        for i in range(len(s)):
            if s[i] == "#":
                s1.pop()
            else:
                s1.append(s[i])
        
        i =0 
        for i in range(len(t)):
            if t[i] == "#":
                s2.pop()
            else:
                s2.append(t[i])
        
        return s1 == s2
        


            
            
            
        

        
