class Solution042:
    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)


    def __find_target__(self, arr, low, high, target, index):
        if low <= high:
            mid = (low + high)//2
            if arr[mid] == target:
                index = mid
                return index
            if arr[mid] < target:
                low = mid+1
            else:
                high = mid-1
            return self.__find_target__(arr, low, high, target, index)
        return -1

    def __find_pivot__(self,arr, low, high, pivot):
        if low <= high:
            mid = (low + high) // 2
            if arr[0] > arr[mid]:
                pivot = mid
                high = mid-1
            elif arr[low] <= arr[mid]:
                low = mid+1
            else:
                high = mid-1
            return self.__find_pivot__(arr,low, high, pivot)
        return pivot

    def binary_search_rotated(self,nums, target):
        pivot = self.__find_pivot__(nums, 0, len(nums)-1, 0)
        print(pivot)
        if pivot != -1:
            index = self.__find_target__(nums, 0, pivot-1, target, -1)
            if index == -1:
                index = self.__find_target__(nums, pivot, len(nums)-1 ,target, -1)
            return index
        return -1


if __name__ == '__main__':
    s42 = Solution042()
    print(s42.binary_search_rotated([9,10,11,1,2,3,4,5,6,7,8], 10))

    ## 0 - 10 //2 -> 5 (3)
    ## pivot = 5 (3)
    ## 0 - 4 //2 -> 2 (11)
    ## pivot = 5 (3)
    ## 3 - 4 //2 --> 3 (1)
    ## 4 - 4 //2 = 4 (2)
