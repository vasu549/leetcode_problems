class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        res=[]
        for i in sentences:
            l=i.split()
            res.append(len(l))

        return max(res)