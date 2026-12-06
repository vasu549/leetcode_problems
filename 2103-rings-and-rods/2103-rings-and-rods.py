class Solution:
    def countPoints(self, rings: str) -> int:
        rods = 0
        for i in range(10): # because 10 rods are there 
            k=str(i)
            if "R"+k in rings and "G"+k in rings  and "B"+k in rings:
                rods = rods +1
        return rods 


        