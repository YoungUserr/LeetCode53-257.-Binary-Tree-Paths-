class Solution:
    def binaryTreePaths(self, root):
        if not root:
            return []
        
        paths = []
        
        def dfs(node, path):
            if path == "":
                path = str(node.val)
            else:
                path = path + "->" + str(node.val)
            
            if not node.left and not node.right:
                paths.append(path)
                return
            
            if node.left:
                dfs(node.left, path)
            if node.right:
                dfs(node.right, path)
        
        dfs(root, "")
        
        return paths