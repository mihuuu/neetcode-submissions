# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        # BFS (level order traversal)
        arr = []
        queue = deque([root])
        while queue:
            node = queue.popleft()
            if not node:
                arr.append("N")
            else:
                arr.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
        return ",".join(arr)
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        arr = data.split(",")
        if arr[0] == 'N':
            return None
        root = TreeNode(int(arr[0]))
        queue = deque([root])
        i = 0
        while queue:
            node = queue.popleft()
            i += 1
            if arr[i] != 'N':
                node.left = TreeNode(int(arr[i]))
                queue.append(node.left)
            i += 1
            if arr[i] != 'N':
                node.right = TreeNode(int(arr[i]))
                queue.append(node.right)
        
        return root


        
