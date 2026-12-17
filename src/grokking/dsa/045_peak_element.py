class Solution045:

    def __init__(self):
        pass
    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def findPeak(self,nums):
        n = len(nums)
        nums[n:n] = [float('-inf')]
        nums[0:0] = [float('inf')]
        for i in range(1, len(nums)-1):
            if nums[i] > nums[i-1] and nums[i] > nums[i+1]:
                return i-1
        return 0
