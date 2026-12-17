# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        curr=head
        l=0
        while curr is not None:
            l = l+1
            curr = curr.next
        curr = head
        for i in range(0,l//2):
            curr=curr.next
        return curr