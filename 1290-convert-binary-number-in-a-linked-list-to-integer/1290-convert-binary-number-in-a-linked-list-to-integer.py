# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def getDecimalValue(self, head: ListNode | None) -> int:
        data = []
        current = head

        while current:
            data.append(current.val)
            current = current.next
        i=0
        result = 0
        for d in data[::-1]:
            result = result + ((2**i)*d)
            i=i+1 

        return result