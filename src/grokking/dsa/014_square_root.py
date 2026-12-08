class Solution014:
    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def mySqrt(self,x):
        if x == 0:
            return 0
        low = 1
        high = x
        root = low
        while low <= high:
            mid = (low + high) //2
            if (mid*mid) <= x:
                root = mid
                low = mid+1
            else:
                high = mid-1

        return root

if __name__ == '__main__':
    s14= Solution014()
    print(s14.mySqrt(4))
    print(s14.mySqrt(9))