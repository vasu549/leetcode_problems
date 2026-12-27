# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        if not head:
            return head

        temp = head
        l=0
        while temp is not None:
            l=l+1
            temp = temp.next
        if l==n:
            newhead=head.next
            return newhead
        temp =head
        pos=l-n
        for i in range(0,pos-1):
            temp=temp.next
        temp.next=temp.next.next
        return head
        