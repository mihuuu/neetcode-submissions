# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        res = float('-inf')
        # max path sum including current code
        # one side (left or right)
        def dfs(node):
            nonlocal res
            if not node:
                return 0
            leftSum = max(dfs(node.left), 0)
            rightSum = max(dfs(node.right), 0)

            downMax = node.val + max(leftSum, rightSum)
            # global max, can include left & right path
            bothMax = node.val + leftSum + rightSum
            res = max(res, bothMax)
            return downMax
        
        dfs(root)
        return res

        
        