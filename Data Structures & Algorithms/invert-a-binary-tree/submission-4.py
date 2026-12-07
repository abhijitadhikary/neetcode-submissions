# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def search(root):
            if not root:
                return None
            if not root.left and not root.right:
                return root

            return TreeNode(root.val, search(root.right), search(root.left))
        
        return search(root)