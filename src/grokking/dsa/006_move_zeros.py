class Solution006:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def moveZeroes(self, nums):
        res = []
        for e in nums:
            if e != 0:
                res.append(e)

        gap = len(nums) - len(res)
        while gap > 0:
            res.append(0)
            gap-=1
        return res

if __name__ == '__main__':
    s6 = Solution006()
    print(s6.moveZeroes([1,2,4,0,0,3,4]))





