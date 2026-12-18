class Solution048:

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

    def __merge_sort__(self, arr):
        if len(arr)<=1:
            return arr
        mid = len(arr)//2
        left = self.__merge_sort__(arr[:mid])
        right = self.__merge_sort__(arr[mid:])
        return self.__merge__(left,right)

    def sortArray(self,nums):
        nums = self.__merge_sort__(nums)

        return nums

if __name__ == '__main__':
    s48 = Solution048()
    print(s48.sortArray([5,4,3,2,1]))