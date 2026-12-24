class TreeNode:
     def __init__(self, data):
         self.data = data
         self.left = None
         self.right = None

class Solution059:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __in_order__(self,root,level_list, curr_level):
        if root is not None:
            if curr_level >= len(level_list):
                level_list.append([str(root.data)])
            else:
                level_list[curr_level].append(str(root.data))
            self.__in_order__(root.left, level_list, curr_level+1)
            self.__in_order__(root.right, level_list, curr_level+1)

    def level_order_traversal(self,root):
        level_list = []
        self.__in_order__(root, level_list, 0)
        res = []
        for arr in level_list:
            res.append(", ".join(arr))
        return "None" if len(res) == 0 else " : ".join(res).strip()

if __name__ == '__main__':
    s59 = Solution059()
    root = TreeNode(100)
    root.left = TreeNode(50)
    root.right = TreeNode(200)
    root.left.left = TreeNode(25)
    root.left.right = TreeNode(75)
    root.right.left = TreeNode(300)
    root.right.right = TreeNode(10)
    root.left.left.left = TreeNode(350)
    root.left.left.right = TreeNode(15)

    print(s59.level_order_traversal(root))

