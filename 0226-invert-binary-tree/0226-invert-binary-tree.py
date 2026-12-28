# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if not root:
            return None
 
        root.left,root.right= root.right,root.left
        self.invertTree(root.left)
        self.invertTree(root.right)

        return root


        #first inver 2 and 7 for 4, now go to 7, swap 6 and 9, go to 9, now for 9,  swap none and none, so nothing happens, now go to none, right as you hit none, we know its not a valid node, now we checked the left of 7, now check right of 7, its 6 , again none and none get swapped, and then we go to none and its invalie, so we checked both left and right of 7 , now we head back to 4, as root.left of 4 is done, now do root.right of 4, ie cswap 1 and 3 for 2, so we get 3 and 1, now go to 3, swap none and none, now go to none, its not valid, so go back to 3, check right of 3, again none and none, so thats done too, mpw 3 is done, soo now we are back at root.right of 2 so do the same with 1, so once this is also done, all traversals are done, now finally, return root
            
        