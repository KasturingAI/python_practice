class TreeNode:
     def __init__(self, data):
         self.data = data
         self.left = None
         self.right = None

class Solution020:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def bst_inorder(self,root, list_nodes):
        if root is not None:
            list_nodes.append(root.data)
            self.bst_inorder(root.left, list_nodes)
            self.bst_inorder(root.right, list_nodes)
        return list_nodes

    def find_target(self,root, k):
        list_nodes = self.bst_inorder(root, [])
        distinct_nodes = set(list_nodes)
        visited = set()
        for item in distinct_nodes:
            if (k-item) in visited:
                return True
            visited.add(item)
        return False

if __name__ == '__main__':
    s20 = Solution020()
    root = TreeNode(10)
    root.left = TreeNode(20)
    root.right = TreeNode(30)
    print(s20.find_target(root, 30))
