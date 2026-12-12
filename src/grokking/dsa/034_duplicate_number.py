import functools
class Solution034:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def find_duplicate(self,nums):
        visited = set()
        for e in nums:
            if e in visited:
                return e
            visited.add(e)
        return 0

if __name__ == '__main__':
    s34 = Solution034()
    print(s34.find_duplicate([1,2,2,3,4,5]))
    print(s34.find_duplicate([1,2,3,3,4,5,6]))