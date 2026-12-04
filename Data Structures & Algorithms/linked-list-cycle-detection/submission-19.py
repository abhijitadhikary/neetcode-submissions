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

        while moving:
            if checkpoint == moving:
                return True
            
            if length == power:
                length = 1
                power = power * 2
                checkpoint = moving
            
            moving = moving.next
            length += 1

        return False