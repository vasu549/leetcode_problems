class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        hashmap=Counter(magazine)
        # iterate through note
        for char in ransomNote:
            if char not in hashmap:
                return False
            elif hashmap[char]==1:
                del hashmap[char]
            else:
                hashmap[char]=hashmap[char]-1
        return True

        