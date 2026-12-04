# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        def reverse(prev, curr):
            if not curr:
                return prev
        
            next = curr.next
            curr.next = prev
            return reverse(curr, next)
        
        return reverse(prev, curr)
        