# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        balanced=[True]
        def height(root):
            if not root:
                return 0
            left=height(root.left)
            right=height(root.right)
            if abs(right-left)>1:
                balanced[0]=False
            
            return 1+max(left,right)
        height(root)
        return balanced[0]

        #name a global variable as true, so if the recursion finishes without a problem the final ans is true, but at any point if the condition fails, we can immediately make the variable false, so that at the end of the recursion it returns false

        #the height finding is the same as max depth code, where we start from the bottom left and keep checking and addign the height
        