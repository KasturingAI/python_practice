class Solution013:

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
    def __merge_sort__(self,nums):
        if len(nums) <= 1:
            return nums
        mid = len(nums)//2
        left = self.__merge_sort__(nums[:mid])
        right = self.__merge_sort__(nums[mid:])
        return self.__merge__(left,right)


    def third_max(self,nums):
        num_set = set(nums)
        nums = list(num_set)
        nums = self.__merge_sort__(nums)
        if len(nums) < 3:
            return nums[len(nums)-1]
        return nums[2]

if __name__ == '__main__':
    s13 = Solution013()
    print(s13.third_max([1,2]))
    print(s13.third_max([1,4,5,6,2]))