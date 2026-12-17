class Solution044:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __find_total_time_taken__(self, arr, mid):
        total_time = 0
        for a in arr:
            total_time += (a + mid -1)//mid
        return total_time

    def __computing_speed__(self, arr, low, high, min_hrs, h):
        if low <= high:
            mid = (low+high)//2
            total_time = self.__find_total_time_taken__(arr, mid)
            if total_time <= h:
                high = mid-1
                min_hrs = mid
            else:
                low = mid+1
            return self.__computing_speed__(arr, low, high, min_hrs, h)
        return min_hrs

    def minEatingSpeed(self,piles, h):
        low = 1
        high = max(piles)
        return self.__computing_speed__(piles, low, high, -1, h)

if __name__ == '__main__':
    s44 = Solution044()
    print(s44.minEatingSpeed([3, 6, 7, 11],8))
    ## 3, 6, 7, 11 (h = 8) (low <= high)
    ## min_speed = 1, max_speed = 11 (mid = 6) --> 1 + 1 + 2 + 2 = 6 <= 8 (res = 6)
    ## min_speed = 1, max_speed = 10 (mid = 5) --> 1 + 2 + 2 + 3 = 8 <= 8 (res = 5)
    ## min_speed = 1, max_speed = 4 (mid = 2) --> 2 + 3 + 4 + 6 = 13 > 8 (res = 2)
    ## min_speed = 3, max_speed = 4 (mid = 3) --> 1 + 2 + 3 + 4  = 10 > 8 (res = 3)
    ## min_speed = 4, max_speed = 4 (mid = 4) --> 1 + 2 + 2 + 3  = 7 < 8 (res = 4)
    ## min_speed = 4, max_speed = 3 (False) res = 4


