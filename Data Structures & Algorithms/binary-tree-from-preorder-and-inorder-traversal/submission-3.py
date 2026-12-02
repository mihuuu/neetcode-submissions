# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indexMap = {}
        for idx, num in enumerate(inorder):
            indexMap[num] = idx
        
        preIdx = 0 # Or global: self.preIndex
        
        # [l, r] is range for inorder
        def dfs(l, r):
            nonlocal preIdx 
            if l > r:
                return None
            rootVal = preorder[preIdx]
            preIdx += 1
            root = TreeNode(rootVal)
            mid = indexMap[rootVal]

            root.left = dfs(l, mid-1)
            root.right = dfs(mid+1, r)
            return root

        return dfs(0, len(preorder)-1)