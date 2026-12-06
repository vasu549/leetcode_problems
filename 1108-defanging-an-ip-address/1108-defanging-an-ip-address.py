class Solution:
    def defangIPaddr(self, ad: str) -> str:
        res = ""
        for i in ad:
            if i!='.': res = res +i
            else: res = res+'[.]' 
        return res



        