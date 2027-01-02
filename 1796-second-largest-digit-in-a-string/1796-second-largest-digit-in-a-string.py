class Solution:
    def secondHighest(self, s: str) -> int:
        digits = list(set([int(char) for char in s if char.isdigit()]))
        digits.sort()
        if len(digits)<=1:
            return -1
        else:
            return digits[-2]