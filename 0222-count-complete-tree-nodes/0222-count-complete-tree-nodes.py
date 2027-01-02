# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        
        if not root :
            return 0

        left = root
        right = root

        lc = 0
        rc = 0

        while left :
            left = left.left
            lc+=1

        while right :
            right = right.right
            rc +=1

        if lc == rc :
            return 2**lc - 1

        return 1 + self.countNodes(root.left) + self.countNodes(root.right)