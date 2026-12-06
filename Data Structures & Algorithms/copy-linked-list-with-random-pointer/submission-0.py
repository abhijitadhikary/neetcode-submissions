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

        dict_nodes = dict()

        while head:
            dict_nodes[head] = [head, None]
            head = head.next
        
        head = Node(-1)
        
        it = head
        for k, v in dict_nodes.items():
            it.next = Node(v[0].val, None, None)
            it = it.next
            dict_nodes[k][1] = it
        
        head = head.next
        
        it = head
        for k, v in dict_nodes.items():
            if v[0].random:
                it.random = dict_nodes[v[0].random][1]
            it = it.next
        
        return head

        
