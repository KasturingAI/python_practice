class TreeNode:
     def __init__(self, data):
         self.data = data
         self.left = None
         self.right = None

class Solution019:
    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def in_order(self,root, sum, target):
        if root is not None:
            sum += root.data
            is_equals_left, sum =  self.in_order(root.left, sum, target)
            is_equals_right, sum = self.in_order(root.right, sum, target)
            if root.left is None and root.right is None:
                is_equals = (sum == target)
                sum -= root.data
                return is_equals, sum
            sum -= root.data
            return (is_equals_left or is_equals_right), sum
        return False, sum

    def hasPathSum(self,root, targetSum):
        if root is None:
            return False
        return self.in_order(root, 0, targetSum)[0]

if __name__ == '__main__':
    tn = TreeNode(3)
    tn.left = TreeNode(4)

    s19 = Solution019()
    print(s19.hasPathSum(tn, 3))