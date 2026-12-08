class Solution_002:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def reverseString(self,s):
        i,j=0,len(s)-1
        characters = list(s)
        while i <= j:
            temp = characters[i]
            characters[i] = characters[j]
            characters[j] = temp
            i+=1
            j-=1
        s = str(characters)
        return s


if __name__ == '__main__':
    s2 = Solution_002()
    print(s2.reverseString('abc'))