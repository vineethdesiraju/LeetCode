# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        #use dfs
        #for any root, max depth = 1+ max(its left nodes, its right nodes )
        #say for 3, its 1+ max of 20->7, or 9, so its basically 3
        #and for 20 , its 1+ max of 15 and 7, so its 2, so now right of 3 is 2, left is 1, so obviously we take 2, and 1+2=3

        #start from least, say 7, max of 7=1+no nodes =1, for 15 also its 1, so for 20 its 1+ max(1,1)=2
        #for 9 its 1+no nodes=1
        #so for 20, max is 2, for 9, max is 1, for 3 its 1+max(1,2)=1+2=3

        if not root:
            return 0
        left=self.maxDepth(root.left)
        right=self.maxDepth(root.right)
        return 1+max(left,right)
        