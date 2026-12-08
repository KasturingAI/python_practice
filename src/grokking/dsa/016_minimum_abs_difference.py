class Solution016:
    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __merge(self, left, right):
        res = []
        i,j=0,0
        while i<len(left) and j<len(right):
            if left[i] <= right[j]:
                res.append(left[i])
                i+=1
            else:
                res.append(right[j])
                j+=1
        res.extend(left[i:])
        res.extend(right[j:])
        return res


    def __merge__sort(self,arr):
        if len(arr) <=1:
            return arr
        mid = len(arr)//2
        left = self.__merge__sort(arr[:mid])
        right = self.__merge__sort(arr[mid:])
        return self.__merge(left,right)

    def __min__(self,num1, num2):
        return num1 if num1 < num2 else num2

    def minimumAbsDifference(self,arr):
        arr = self.__merge__sort(arr)
        min_diff= float('inf')
        for i in range(1, len(arr)):
            min_diff = self.__min__(min_diff,arr[i]-arr[i-1])
        res = []
        for i in range(1, len(arr)):
            if (arr[i]-arr[i-1]) == min_diff:
                res.append([arr[i-1], arr[i]])
        return res

if __name__ == '__main__':
    s16 = Solution016()
    print(s16.minimumAbsDifference([-20,-11,-14,-5,-8]))
