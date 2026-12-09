# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:

        count = 0 

        def pathMax(root, maximum):     
            nonlocal count 

            if not root:
                return

            maximum = max(root.val, maximum)

            if root.val >= maximum: 
                count += 1 
            
            pathMax(root.left, maximum)
            pathMax(root.right, maximum)
        
        pathMax(root, root.val)

        return count 