class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack=[] # LIFO
        n=len(asteroids)
        for i in range(0,n):
            if asteroids[i]>0:
                stack.append(asteroids[i])
            else:
                # if the element is negitive 
                while stack and (stack[-1]>0) and (abs(asteroids[i])>stack[-1]):
                    stack.pop()
                if len(stack)!=0 and stack[-1]==abs(asteroids[i]):
                    stack.pop()
                elif  len(stack)==0 or stack[-1]<0:
                    stack.append(asteroids[i])

        return stack

        