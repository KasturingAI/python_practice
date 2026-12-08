class Solution010:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)


    def __max__(self, num1, num2):
        return num1 if num1 > num2 else num2

    def find_max_average(self,nums, k):
        arr_sum = []
        arr_sum.append(nums[0])
        for i in range(1,len(nums)):
            arr_sum.append(arr_sum[i-1] + nums[i])
        max_avg = arr_sum[k-1]/k
        i=1
        while (i+k) <= len(nums):
            max_avg = self.__max__(max_avg, (arr_sum[i+k-1]-arr_sum[i-1])/k)
            i+=1
        return round(max_avg,2)

if __name__ == '__main__':
    s10 = Solution010()
    print(s10.find_max_average([7,-8,5,10,-6],3))
