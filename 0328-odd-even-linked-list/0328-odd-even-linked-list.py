# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if not head:
            return head
        # collecting the odd index
        temp =head
        res=[]
        while temp is not None:
            res.append(temp.val)
            if temp.next:
                temp = temp.next.next
            else:
                break
        
        temp =head.next

        while temp is not None:
            res.append(temp.val)
            if temp.next:
                temp = temp.next.next
            else:
                break
        temp =head
        i=0
        while temp is not None:
            
            temp.val = res[i]
            i=i+1
            temp =temp.next

        return head

