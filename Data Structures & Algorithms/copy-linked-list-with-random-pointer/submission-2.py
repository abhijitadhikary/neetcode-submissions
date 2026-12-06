"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return head

        it = head

        while it:
            it.next = Node(it.val, it.next)
            it = it.next.next
        
        head_new = Node(-1)
        it_new = head_new

        it = head

        while it:
            it_new.next = it.next
            it_new = it_new.next
            if it.random:
                it_new.random = it.random.next

            it = it.next.next
        it_new.next = None

        
        return head_new.next