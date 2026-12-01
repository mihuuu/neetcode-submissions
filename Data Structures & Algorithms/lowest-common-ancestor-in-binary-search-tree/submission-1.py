# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # iterative (BST is ordered)
        if not root:
            return None
        cur = root
        while cur:
            # both smaller than node, move to the left
            if p.val < cur.val and q.val < cur.val:
                cur = cur.left
            # both larger than node, move to the right  
            elif p.val > cur.val and q.val > cur.val:
                cur = cur.right
            # one in the left, one in the right (different sides)
            # current node is LCA
            else:
                return cur
        
        return None

