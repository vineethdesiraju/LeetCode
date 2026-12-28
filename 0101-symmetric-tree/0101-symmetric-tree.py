# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        #this function is only giving us the root, we need to check if both sides are symmetric, so we need root.left and root,right for every case, so take a function that takes input args are .right and .left, and pass root initially
        
        #we cant call isSymmetric to check if root.right equals root.left, coz it only has root as its arg, so in this case we cant call it recursvely everytime, hence we make a new function

        def isMirror(t1,t2):
            if not t1 and not t2:
                return True
            if (not t1 and t2) or (not t2 and t1):
                return False
            return (t1.val==t2.val and isMirror(t1.left,t2.right) and isMirror(t1.right,t2.left))
        ans=isMirror(root.left,root.right)
        return ans
        