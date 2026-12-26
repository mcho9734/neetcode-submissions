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

#Can use multiple assignment to swap root.right and root.left without creating a temp variable -> can eliminate the elif/else statements. It doesn't matter if
#root.right or root.left is None (no error).
