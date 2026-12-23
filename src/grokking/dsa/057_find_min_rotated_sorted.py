class Solution057:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __binary_search(self, arr, low, high, index):
        if low <= high:
            mid = (low + high) // 2
            if arr[0] > arr[mid]:
                index = mid
                high = mid-1
            else:
                low = mid+1
            return self.__binary_search(arr, low, high, index)
        return index
    def find_min_in_rotated_array(self,arr):
        pivot = self.__binary_search(arr, 0, len(arr)-1, 0)
        print(f'Pivot Index is {pivot}')
        return arr[pivot]

if __name__ == '__main__':
    s57 = Solution057()
    print(s57.find_min_in_rotated_array([6,7,8,1,2,3,4,5]))
    print(s57.find_min_in_rotated_array([1,2,3,4,5,6,7,8,9]))
    print(s57.find_min_in_rotated_array([7,8,9,10,11,1,2,3,4,5,6]))

