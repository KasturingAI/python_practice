class Solution036:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)


    def __merge__(self, left, right):
        res = []
        i,j=0,0
        while i < len(left) and j < len(right):
            if left[i][0] < right[j][0]:
                res.append(left[i])
                i+=1
            elif left[i][0] == right[j][0]:
                if left[i][1] < right[j][1]:
                    res.append(left[i])
                    i+=1
                else:
                    res.append(right[j])
                    j+=1
            else:
                res.append(right[j])
                j+=1
        while i < len(left):
            res.append(left[i])
            i+=1
        while j < len(right):
            res.append(right[j])
            j+=1
        return res

    def __merge_sort__(self,arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr)//2
        left = self.__merge_sort__(arr[mid:])
        right = self.__merge_sort__(arr[:mid])
        return self.__merge__(left, right)

    def __min__(self, n1, n2):
        return n1 if n1 <= n2 else n2

    def __max__(self, n1, n2):
        return n1 if n1 > n2 else n2

    def merge_intervals(self,intervals):
        intervals = self.__merge_sort__(intervals)
        i=0
        while i < len(intervals)-1:
            if ((intervals[i+1][0] <= intervals[i][1] <= intervals[i+1][1])
                    or (intervals[i][1] > intervals[i+1][1])):
                intervals[i][0] = self.__min__(intervals[i][0], intervals[i+1][0])
                intervals[i][1] = self.__max__(intervals[i][1], intervals[i+1][1])
                intervals.remove(intervals[i+1])
            else:
                i+=1

        return intervals

if __name__ == '__main__':
    s36 = Solution036()
    print(s36.merge_intervals([[4,6],[3,7],[1,5]]))
    print(s36.merge_intervals([[1,5],[4,6],[11,15],[6,8]]))
    print(s36.merge_intervals([[1,5]]))
    print(s36.merge_intervals([[1,9],[3,8],[4,4]]))
    print(s36.merge_intervals([[1,2],[8,8],[3,4]]))

