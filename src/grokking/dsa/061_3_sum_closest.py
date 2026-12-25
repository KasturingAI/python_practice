class Solution061:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)


    def __merge__(self,left, right):
        res = []
        i,j=0,0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                res.append(left[i])
                i+=1
            else:
                res.append(right[j])
                j+=1
        res.extend(left[i:])
        res.extend(right[j:])
        return res


    def __merge_sort__(self, nums):
        if len(nums) <= 1:
            return nums
        mid = len(nums)//2
        left = self.__merge_sort__(nums[:mid])
        right = self.__merge_sort__(nums[mid:])
        return self.__merge__(left, right)

    def __check_mod__(self, num):
        return -num if num < 0 else num

    def threeSumClosest(self,nums, target):
        nums = self.__merge_sort__(nums)
        min_diff = float('inf')
        best_sum = 0
        for i in range(0, len(nums)):
            for j in range(i+1, len(nums)):
                sum_key = nums[i] + nums[j]
                k = j+1
                while k < len(nums):
                    curr_sum = nums[k] + sum_key
                    diff = self.__check_mod__(target-curr_sum)
                    if diff <= min_diff:
                        min_diff = diff
                        best_sum = curr_sum
                    k+=1
        return best_sum


if __name__ == '__main__':
    s61 = Solution061()
    print(s61.threeSumClosest([-6,4,-1,9,2],8))
    # [-6,4,-1,9,2]
    # -6, -1, 2, 4, 9


