class Solution001:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def is_palindrome(self,s):
        left,right = 0,len(s)-1
        while left <= right:
            if s[left] != s[right]:
                return False
            left+=1
            right-=1
        return True

if __name__ == '__main__':
    s = Solution001()
    print(s.is_palindrome('aabbaa'))
    print(s.is_palindrome('hello'))