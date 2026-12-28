# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        res=[]
        def dfs(node):
            if not node:
                return
            dfs(node.left)
            res.append(node.val)
            dfs(node.right)
        dfs(root)
        return res

        '''   1
            // \\
           2    3
         //
         4

         first we are at 1, its a node, so we go to the left, 2 its a node, so go to 4, now 4 left is not node, so return , append 4, and check its right, its also none, so now the left of 2 is done, so print 2, now check right of 2, its none, so the left of 1 is also done, so print 1, now check right of 1, its 3, its a node, so check left of 3, its none, so print 3, check right of 3, its none, so the right of 1 is also checked, so all calls are done, so return res
         '''