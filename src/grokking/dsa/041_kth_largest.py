class Solution041:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def find_kth_largest(self,nums, k):
        nums.sort(reverse=True)
        return nums[k-1]