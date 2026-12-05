# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return
        
        def reverse_linkedlist(head):
            prev = None
            while head:
                next = head.next
                head.next = prev
                prev = head
                head = next
            return prev

        slow = head
        fast = head.next

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        head_rev = reverse_linkedlist(slow.next)
        slow.next = None

        head_merged = head

        while head and head_rev:
            head_next = head.next
            head_rev_next = head_rev.next

            head.next = head_rev
            head_rev.next = head_next
            
            head = head_next
            head_rev = head_rev_next

        head = head_merged