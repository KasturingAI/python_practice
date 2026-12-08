class Solution007:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def is_happy_number(self,n):
        visited = set()
        while n > 0 and n not in visited:
            visited.add(n)
            temp = n
            curr_sum = 0
            while temp > 0:
                rem = temp%10
                temp = (temp//10)
                curr_sum += (rem*rem)
            n = curr_sum

        if n == 1:
            return True
        return False

if __name__ == '__main__':
    s7= Solution007()
    print(s7.is_happy_number(25734))




