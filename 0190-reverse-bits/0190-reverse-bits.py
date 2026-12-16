class Solution:
    def reverseBits(self, n: int) -> int:
        bit_32 = format(n,'032b')
        rev32bit=bit_32[::-1]
        return int(rev32bit,2)

        