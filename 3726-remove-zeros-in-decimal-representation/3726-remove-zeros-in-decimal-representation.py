class Solution:
    def removeZeros(self, n: int) -> int:
        a=str(n)
        a=list(a)
        res=''
        for i in a:
            if i!='0':
                res = res+i
        return int(res)