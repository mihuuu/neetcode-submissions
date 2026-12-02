# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # inorder traversal (iterative)
        stack = []
        cur = root

        while stack or cur:
            # push all left nodes (go deepest)
            while cur:
                stack.append(cur)
                cur = cur.left
            # pop the next smalleset node
            cur = stack.pop()
            k -= 1
            if k == 0:
                return cur.val
            # move to right subtree
            cur = cur.right
        
        return