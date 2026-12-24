class Solution058:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def generate(self,numRows):
        pascal_arr = [[1]]
        for i in range(1, numRows):
            temp_arr = [1]
            for j in range(1, len(pascal_arr[i-1])):
                sum = pascal_arr[i-1][j-1]+pascal_arr[i-1][j]
                temp_arr.append(sum)
            temp_arr.append(1)
            pascal_arr.append(temp_arr)
        return pascal_arr

if __name__ == '__main__':
    s58 = Solution058()
    print(s58.generate(1))
    print(s58.generate(2))
    print(s58.generate(3))
    print(s58.generate(4))
    print(s58.generate(5))
    print(s58.generate(6))
    # [1]
    #[1,1]
    #[1,2,1]
    #[1,3,3,1]
    #[1,4,6,4,1]