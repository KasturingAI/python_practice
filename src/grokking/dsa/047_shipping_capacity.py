import functools


class Solution047:
    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)


    def __compute_days__(self, arr, capacity):
        days = 1
        curr_load = 0
        for i in range(0, len(arr)):
            if (curr_load + arr[i]) > capacity:
                days += 1
                curr_load = 0
            curr_load += arr[i]
        return days

    def __find_capacity__(self, arr, low, high, days):
        if low <= high:
            mid = (low + high)//2
            days_taken = self.__compute_days__(arr, mid)
            if days_taken <= days:
                high = mid-1
            else:
                low = mid+1
            return self.__find_capacity__(arr, low, high, days)
        return low

    def shipWithinDays(self,weights, days):
        low = max(weights)
        high = sum(weights)
        min_cap = self.__find_capacity__(weights, low, high, days)
        return min_cap

if __name__ == '__main__':
    s47 = Solution047()
    print(s47.shipWithinDays([3,1,4,2,5],3))
    print(s47.shipWithinDays([8], 1))
    print(s47.shipWithinDays([1,3,5,7,9], 2))
    print(s47.shipWithinDays([10,10,10,10,10,10], 4))
    print(s47.shipWithinDays([4,2,7,1,5], 5))

