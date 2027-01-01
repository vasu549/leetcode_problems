class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stack1=[]
        stack2=[]

        for ch in list(s):
            if ch!='#':
                stack1.append(ch)
            else:
                if len(stack1)>0:
                    stack1.pop()

        for ch in list(t):
            if ch!='#':
                stack2.append(ch)
            else:
                if len(stack2)>0:
                    stack2.pop()
        return stack1==stack2
            
        