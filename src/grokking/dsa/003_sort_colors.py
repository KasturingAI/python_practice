class Solution_003:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)


    def __merge__(self, left, right):
        res = []
        i=0
        j=0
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

    def __merge__sort__(self,arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr) //2
        left = self.__merge__sort__(arr[mid:])
        right = self.__merge__sort__(arr[:mid])
        return self.__merge__(left,right)

    def sort_colors(self,colors):
        return self.__merge__sort__(colors)

if __name__== '__main__':
    s3 = Solution_003()
    print(s3.sort_colors([1,2,2,2,2,1,0,0,0]))