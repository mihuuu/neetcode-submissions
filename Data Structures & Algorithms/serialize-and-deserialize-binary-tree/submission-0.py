# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        # DFS, preorder (root -> left -> right)
        arr = []
        def dfs(node):
            if not node:
                arr.append('N')
                return
            arr.append(str(node.val))
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        return ",".join(arr)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if not data:
            return None
        arr = data.split(",")
        i = 0
        
        def dfs():
            nonlocal i
            if arr[i] == 'N':
                i += 1
                return None
            node = TreeNode(int(arr[i]))
            i += 1
            node.left = dfs()
            node.right = dfs()
            return node
        
        return dfs()



