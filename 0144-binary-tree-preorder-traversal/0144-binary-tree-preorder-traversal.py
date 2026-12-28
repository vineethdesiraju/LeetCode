# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        #we create a helper function coz if we dont, then for every recursion we will get a new res list, so it becomes a problem
        res=[]
        def dfs(node):
            if node is None:
                return None
            res.append(node.val)
            dfs(node.left) 
            dfs(node.right)
        dfs(root)
        return res
