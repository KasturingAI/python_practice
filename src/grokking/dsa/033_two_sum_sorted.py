class Solution033:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def twoSum(self,numbers, target):
        visited = set()
        index_map = {}
        res = []
        for i in range(0, len(numbers)):
            if (target-numbers[i]) in visited:
                if i != index_map[target-numbers[i]]:
                    res.append([index_map[target-numbers[i]]+1, i+1])
            visited.add(numbers[i])
            if numbers[i] not in index_map:
                index_map[numbers[i]] = i
            res.sort(key=lambda x:x[0])
        return res[0]

if __name__ == '__main__':
    s33 = Solution033()
    #print(s33.twoSum([2,3,7,11,15],9))
    #print(s33.twoSum([-4,6],2))
    #print(s33.twoSum([-15,-9,-3,0,4,8,14],-5))
    #print(s33.twoSum([-8,3,3,5,12],6))
    #print(s33.twoSum([-100,-50,-20,10,35,75,120],20))
    #print(s33.twoSum([1,5,12,18,24,31,45], 36))
    print(s33.twoSum([2,2,2,7,11,15],13))



