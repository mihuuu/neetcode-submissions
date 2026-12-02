# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # root = first node of preorder
        # split inorder list by root node: left & right subtree

        # Bad: mid = inorder.index(rootVal) 
        # list.index() takes O(N) per node
        # Optimize: use HashMap to get value index
        indexMap = {}
        for idx, num in enumerate(inorder):
            indexMap[num] = idx

        # Bad: slicing create a new list each recursion
        # root.left = self.buildTree(preorder[1 : mid + 1], inorder[:mid])
        # root.right = self.buildTree(preorder[mid + 1 :], inorder[mid + 1 :])
        # Optimize: use array range

        def dfs(preStart, inStart, size):
            if size == 0:
                return None
            rootVal = preorder[preStart]
            root = TreeNode(rootVal)
            mid = indexMap[rootVal]
            leftSize = mid - inStart
            rightSize = size - leftSize - 1

            root.left = dfs(preStart+1, inStart, leftSize)
            root.right = dfs(preStart+leftSize+1, mid+1, rightSize)
            return root

        return dfs(0, 0, len(preorder))