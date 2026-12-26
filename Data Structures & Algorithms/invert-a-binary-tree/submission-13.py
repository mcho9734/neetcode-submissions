# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root:
            if not root.right and not root.left:
                return root
            elif root.right:
                temp = TreeNode(root.right.val, root.right.left, root.right.right)
                root.right = self.invertTree(root.left)
                root.left = self.invertTree(temp)
            else:
                root.right = self.invertTree(root.left)
                root.left = None
        return root

#Note: Don't need that many if-else statements to check if root.right and root.left exist. If they don't exist, then they will return None & not attempt to invert children.
