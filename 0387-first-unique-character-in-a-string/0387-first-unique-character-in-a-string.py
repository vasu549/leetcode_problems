class Solution:
    def firstUniqChar(self, s: str) -> int:
        # for i in range(len(s)):
        #     if s[i] not in s[i+1:]:
        #         return i
        #     else:
        #         continue
        # return -1

        hashmap=Counter(s)
        for key,value in hashmap.items():
            if value==1:
                return s.index(key)
        return -1


