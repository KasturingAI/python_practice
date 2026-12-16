class Solution043:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __find_non_repeating__(self, arr, low, high, index):
        if low <= high:
            mid = (low + high)//2
            if arr[mid-1] != arr[mid] and arr[mid+1] != arr[mid]:
                index = mid
                return index
            if arr[mid] == arr[mid-1]:
                if (mid%2) != 0:
                    high = mid-1
                else:
                    low = mid+1
            elif arr[mid] == arr[mid+1]:
                if (mid%2) != 0:
                    low = mid+1
                else:
                    high = mid-1
            return self.__find_non_repeating__(arr, low, high, index)
        return index


    def single_non_duplicate(self,nums):
        n = len(nums)
        nums[n:n] = [10_000_000]
        nums[0:0] = [0]
        index = self.__find_non_repeating__(nums, 1, len(nums)-2, -1)
        return nums[index]

    ## [1,2,2,3,3,4,4]
    ##  0 1 2 3 4 5 6

if __name__ == '__main__':
    s43 = Solution043()
    print(s43.single_non_duplicate([1,2,2,3,3,4,4]))
    print(s43.single_non_duplicate([1,1,2,2,3,3,4]))
    print(s43.single_non_duplicate([1,1,2,2,3,4,4]))
    print(s43.single_non_duplicate([1,1,2,3,3,4,4]))