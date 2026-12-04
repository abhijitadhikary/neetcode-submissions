# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head or not head.next:
            return False
        checkpoint = head
        moving = head.next

        length = 1
        power = 1

        while moving != None:
            if moving == checkpoint:
                return True
            if length == power:
                power *= 2
                length = 1
                checkpoint = moving
            
            moving = moving.next
            length += 1

        return False