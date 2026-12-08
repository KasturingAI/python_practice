class Solution027:
    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __max__(self, n1, n2):
        return n1 if n1 > n2 else n2

    def maxPower(self,s):
        max_sub_str = -1
        i,j=0,0
        while i < len(s) and j < len(s):
            if s[i] == s[j]:
                j+=1
                continue
            max_sub_str = self.__max__(max_sub_str,(j-i))
            i+=1
        max_sub_str = self.__max__(max_sub_str,(j-i))
        return max_sub_str

if __name__ == '__main__':
    s27 = Solution027()
    print(s27.maxPower('abbbbbcdd'))