class Solution049:

    def __init__(self):
        pass
    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __modulus__(self,val):
        return -val if val < 0 else val

    def checkValidString(self,s):
        if s == '*':
            return True
        star_count = 0
        stack = []
        for i in range(len(s)):
            if s[i] == '*':
                star_count += 1
            elif s[i] == ')':
                if len(stack) == 0:
                    if star_count > 0:
                        stack.append('(')
                        star_count-=1
                    else:
                        return False
                elif len(stack) > 0:
                    stack.pop()
            else:
                stack.append(s[i])
        return len(stack) == 0 or (len(stack) == self.__modulus__(star_count))

if __name__ == '__main__':
    s49 = Solution049()
    print(s49.checkValidString(")((*"))
    print(s49.checkValidString("(()())"))
    print(s49.checkValidString("*"))
    print(s49.checkValidString("(*)"))
    print(s49.checkValidString(")((*"))
    print(s49.checkValidString(")"))
    print(s49.checkValidString("(*"))