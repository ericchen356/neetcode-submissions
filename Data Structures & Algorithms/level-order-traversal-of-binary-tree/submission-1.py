# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        # bfs implementation 
        
        res = []

        def levels(root, idx, res): 
            if not root: 
                return

            if len(res) < idx + 1: 
                res.append([])

            res[idx].append(root.val)
            levels(root.left, idx + 1, res)
            levels(root.right, idx + 1, res)

        levels(root, 0, res)

        return res 
