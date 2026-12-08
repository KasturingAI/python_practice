from cmath import acos


class Solution023:

    def __init__(self):
        pass
    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def checkIfPangram(self,sentence):
        arr = [0 for _ in range(0,26)]
        for w in list(sentence):
            ascii = ord(w)-97
            arr[ascii] = 1
        for i in range(0,26):
            if arr[i] == 0:
                return False
        return True

if __name__ == '__main__':
    s23 = Solution023()
    print(s23.checkIfPangram('abcdefghijklmnopqrstuvwxyzaaa'))