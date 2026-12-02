# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float('-inf')
        # postorder traversal (left->right->root)
        # max downward path sum including current code
        # only one direction (left or right)
        def dfs(node):
            nonlocal res
            if not node:
                return 0
            # if negative sum: not include this path
            leftSum = max(dfs(node.left), 0)
            rightSum = max(dfs(node.right), 0)

            # global max: node can connect left & right path
            bothMax = node.val + leftSum + rightSum
            res = max(res, bothMax)

            # single path (one side)
            singleMax = node.val + max(leftSum, rightSum)
            return singleMax
        
        dfs(root)
        return res

        
        