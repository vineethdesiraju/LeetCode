# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if not root: #empty node, no path satisfies
            return False
        if not root.right and not root.left: #if no children, root should be equal to target
            return root.val==targetSum
        remaining=targetSum-root.val #if children exist, then first subtrack root val from target, and check if remaining can be satisfied by the children
        return self.hasPathSum(root.left, remaining) or self.hasPathSum(root.right, remaining)

        