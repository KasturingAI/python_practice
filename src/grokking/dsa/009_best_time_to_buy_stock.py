class Solution009:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def max_profit(self,prices):
        min_price = float('inf')
        max_profit = 0
        for p in prices:
            if p < min_price:
                min_price = p
            if p-min_price > max_profit:
                max_profit = (p-min_price)

        return max_profit

if __name__ == '__main__':
    s9 = Solution009()
    print(s9.max_profit([7, 1, 5, 3, 6, 4]))
