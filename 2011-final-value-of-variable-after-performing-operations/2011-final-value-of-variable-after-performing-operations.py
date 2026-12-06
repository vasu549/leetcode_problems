class Solution:
    def finalValueAfterOperations(self, x1: list[str]) -> int:
        x=0
        for i in x1:
            if i=='--X' or i=='X--' : x=x-1
            # if i=='X--': x=x-1
            if i=='X++' or i=='++X': x=x+1
            # if i=='++X': x=x+1
        return x
        