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
        def createNode(val):
            if val == 'N':
                return None
            return TreeNode(int(val))

        root = createNode(arr[0])
        if not root:
            return None
        queue = deque([root])
        i = 0
        while queue:
            node = queue.popleft()
            i += 1
            node.left = createNode(arr[i])
            i += 1
            node.right = createNode(arr[i])
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        return root


        
