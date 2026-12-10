class Solution030:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def two_sum(self,arr, t):
        visited = set()
        index_dict = {}
        for i in range(0,len(arr)):
            if (t-arr[i]) in visited:
                return [i,index_dict[(t-arr[i])]]
            visited.add(arr[i])
            index_dict[arr[i]] = i
        return []

if __name__ == '__main__':
    s30 = Solution030()
    print(s30.two_sum([2,4,6,8,10,19],21))
    print(s30.two_sum([-4,-8,0,-7,-3,-10],-15))
    print(s30.two_sum([-1,9,56,12,-13,-6,23,19,71,-56,-14],-44))
    print(s30.two_sum([3,3],6))
    print(s30.two_sum([49,17,15,22,-45,29,18,-15,11,37,12,-52],0))
