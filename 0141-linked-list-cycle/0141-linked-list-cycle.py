# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # brute solution

        # if head==None:
        #     return 0
    
        # curr = head
        # my_set=set()
        # while curr is not None:
        #     if curr in  my_set:
        #         return True
        #     else:
        #         my_set.add(curr)
        #     curr =curr.next
        # return False

        # slow and fast  pointer approach 
        slow,fast=head,head
        while fast is not None and fast.next is not None:
            slow=slow.next
            fast=fast.next.next
            if slow==fast:
                return True
        return False







        