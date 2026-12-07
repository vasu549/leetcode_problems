class Solution:
    def minimumBuckets(self, h: str) -> int:
        # if '.' not in h[1:-1]:
        #     return -1 

        # food = 0
        # for i in range(len(h)-1):
        #     if h[i]=='H' and h[i+1]=='.' or h[i]=='.' and h[i+1]=='H' :
        #         food = food+1 
        #         i=i+2
            
        # return food
        n=h.count('.')
        
        if 'HHH' in 'H'+h+'H':
            return -1
    
        return h.count('H')-h.count('H.H')












        