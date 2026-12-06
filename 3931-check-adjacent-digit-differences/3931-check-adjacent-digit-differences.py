class Solution:
    def isAdjacentDiffAtMostTwo(self, s: str) -> bool:

        res = ""
        for i in range(len(s)-1):
            a=s[i]
            b=s[i+1]
            if abs(int(a)-int(b))>2: return False
        return True
        
                
    








