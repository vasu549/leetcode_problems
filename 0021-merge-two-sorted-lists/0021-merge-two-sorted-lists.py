# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        res =[]
        temp1=list1
        temp2=list2
        while temp1:
            res.append(temp1.val)
            temp1 = temp1.next
        while temp2:
            res.append(temp2.val)
            temp2 =temp2.next

        res.sort()
        if not res:
            return None

        newhead=ListNode(res[0])
        curr=newhead
        for i in res[1:]:
            curr.next=ListNode(i)
            curr = curr.next
        return newhead
        
        