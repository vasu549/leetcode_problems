# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        temp =head
        stack =[]
        while temp is not None:
            stack.append(temp.val)
            temp = temp.next
        stack=sorted(stack,reverse=True)
        temp = head
        while temp!=None:
            e=stack.pop()
            temp.val=e
            temp =temp.next
        return head