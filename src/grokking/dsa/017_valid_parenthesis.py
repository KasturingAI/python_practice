class Solution017:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __is__closing__(self,s):
        return s == '}' or s == ')' or s == ']'

    def __get__matching__open(self,s):
        if s == '}':
            return '{'
        elif s == ')':
            return '('
        else:
            return '['

    def is_valid(self,s):
        braces = []
        for i in range(len(s)):
            if not self.__is__closing__(s[i]):
                braces.append(s[i])
            elif len(braces) > 0:
                last_one = braces.pop(len(braces)-1)
                if last_one != self.__get__matching__open(s[i]):
                    return False
            else:
                return False
        return len(braces) == 0

if __name__ == '__main__':
    s17 = Solution017()
    print(s17.is_valid('()()(){}[({})]'))
    print(s17.is_valid('()()(){}[({{})]'))

