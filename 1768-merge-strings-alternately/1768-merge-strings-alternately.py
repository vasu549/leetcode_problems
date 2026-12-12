class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:

        n1=len(word1)
        n2=len(word2)

        res=''
        for i,j in zip(word1,word2):
            res=res+i
            res=res+j

        if n2>n1:
            res1=word2[n1:]
            return res+res1
        if n1>n2:
            res2=word1[n2:]
            return res+res2


        return res
