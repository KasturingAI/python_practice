class Solution060:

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

    def __binary_search__(self, nums, low, high, key, index):
        if low <= high:
            mid = (low + high)//2
            if nums[mid] == key:
                index = mid
                return index
            if nums[mid] < key:
                low = mid+1
            else:
                high = mid-1
            return self.__binary_search__(nums, low, high, key, index)
        return index
    def three_sum(self,nums):
        nums = self.__merge_sort__(nums)
        result = []
        visited = set()
        for i in range(0, len(nums)):
            for j in range(i+1, len(nums)):
                sum_key = nums[i] + nums[j]
                index = self.__binary_search__(nums, j+1, len(nums)-1, -sum_key, -1)
                if index != -1 :
                    key = ",".join([str(nums[i]), str(nums[j]), str(nums[index])])
                    if key not in visited:
                        result.append([nums[i], nums[j], nums[index]])
                        visited.add(key)
        return result


if __name__ == '__main__':
    s60 = Solution060()
    print(s60.three_sum([-3,-1,0,1,2,3,-2,4]))
    ### -3, -2, -1, 0, 1, 2, 3, 4


