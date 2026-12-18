class Solution046:

    def __init__(self):
        pass
    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __binary_search__(self, arr, low, high, key, index):
        if low <= high:
            mid = (low + high)//2
            if arr[mid] == key:
                index = mid
                return index
            if arr[mid] < key:
                low = mid+1
            else:
                high = mid-1
            return self.__binary_search__(arr, low, high, key, index)
        return index
    def searchMatrix(self,matrix, target):
        for arr in matrix:
            index = self.__binary_search__(arr, 0, len(arr)-1,target, -1)
            if index != -1:
                return True
        return False

if __name__ == '__main__':
    s46= Solution046()
    print(s46.searchMatrix([[1,2,3,4,5],[6,7,8,9,10]],6))