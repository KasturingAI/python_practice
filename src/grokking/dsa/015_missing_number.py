import functools


class Solution015:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def find_missing_number(self,nums):
        n = len(nums)
        total_sum = (n*(n+1))//2
        run_sum = functools.reduce(lambda x,y:x+y,nums)
        return total_sum-run_sum

if __name__ == '__main__':
    s15 = Solution015()
    print(s15.find_missing_number([3,0,1,4]))

