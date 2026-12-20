class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        counts,countt=Counter(s),Counter(t)
        for char in t:
            
            if t.count(char)>s.count(char):
                return char
        