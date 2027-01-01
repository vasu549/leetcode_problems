class Solution:
    def isValid(self, s: str) -> bool:
        if len(list(s))%2==1:
            return False
        stack=[]
        for ch in list(s):
            if ch=='(' or ch =='[' or ch=='{':
                stack.append(ch)
            else:
                if len(stack)==0:
                    return False
                top = stack.pop()
                if ch==')' and top !='(':
                    return False
                if ch==']' and top !='[':
                    return False
                if ch=='}' and top !='{':
                    return False
                    # or ch==']' and top =='[' or ch=='}' and top =='{':
                
        return len(stack)==0

    