class Solution:
    def isPalindrome(self, s: str) -> bool:
        if s==" ":
            return True
        s=''.join([str(i) for i in s if i.isdigit() or i.isalpha()])
        s=s.lower()
        return s==s[::-1]
        