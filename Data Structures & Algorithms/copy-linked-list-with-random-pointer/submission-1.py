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
        dict_nodes = {}
        it = head
        head_new = Node(-1)
        it_new = head_new

        while it:
            it_new.next = Node(it.val)
            it_new = it_new.next

            dict_nodes[it] = [it, it_new]
            it = it.next
        
        head_new = head_new.next
        it_new = head_new

        for k, v in dict_nodes.items():
            if v[0].random:
                it_new.random = dict_nodes[v[0].random][1]
            it_new = it_new.next

        return head_new