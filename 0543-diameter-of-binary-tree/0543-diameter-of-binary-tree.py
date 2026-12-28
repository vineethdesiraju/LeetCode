# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        #diameter= height of left subtree+height of right subtree
        #so for 1, its 2+1 =3
        #for 2 its 1+1, coz its 4-2-5
        #declare a global max diameter and keep updating it if we keep finding a better diameter than the before one

        largest=[0]
        def height(root):
            if root is None:
                return 0
            left_height=height(root.left)
            right_height=height(root.right)
            diameter= left_height+right_height
            largest[0]=max(diameter,largest[0])

            return 1+max(right_height,left_height) #so that the max height can go to the parent 

        height(root)
        return largest[0]

        
        