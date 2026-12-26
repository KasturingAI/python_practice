class Solution062:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def subarraySum(self,nums, k):
        count = 0
        prefix_sum_dict = {}
        prefix_sum = 0
        prefix_sum_dict[0] = 1
        for i in range(0, len(nums)):
            prefix_sum += nums[i]
            count += 0 if prefix_sum-k not in prefix_sum_dict else prefix_sum_dict[prefix_sum-k]
            if prefix_sum in prefix_sum_dict:
                prefix_sum_dict[prefix_sum] += 1
            else:
                prefix_sum_dict[prefix_sum] = 1
        return count

if __name__ == '__main__':
    s62 = Solution062()
    print(s62.subarraySum([2,3,1,2,4,3],6))
    """
    prefix[0] = 1
    prefix[2] = 1
    prefix[5] = 1
    prefix[6] = 1 // count = 1 from prefix[0]
    prefix[8] = 1 // count = 2 from prefix[2]
    prefix[12] = 1 // count 3 from prefix[6]
    prefix[15] = 1 // count == 3 answer
     """
    print(s62.subarraySum([1,-1,0,2,-2], 0))
    """
    prefix[0] = 1 // pre_sum = 0 // count = 0
    prefix[1] = 1 // pre_sum = 1 // count = 0
    prefix[0] = 2 // pre_sum = 0 // count = 1
    prefix[0] = 3 // pre_sum = 0 // count = 3
    prefix[2] = 1 // pre_sum = 2 // count = 3
    prefix[0] = 4 // pre_sum = 0 // count = 6 (previous data)
    
    """

    print(s62.subarraySum([7], 7))
    print(s62.subarraySum([3,-5,2,-1,4,-3,1], -2))
    print(s62.subarraySum([0,0,0,0,0], 0))
