# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head

        curr = head
        stack = []
        
        while curr:
            stack.append(curr.val)
            curr = curr.next

        head = ListNode(stack.pop(), None)
        curr = head
        while stack:
            curr.next = ListNode(stack.pop())
            curr = curr.next
        return head
