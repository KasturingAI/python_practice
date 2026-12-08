class Solution024:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def first_unique_char(self,s):
        char_count = {}
        for i in range(0, len(s)):
            if s[i] in char_count:
                char_count[s[i]]['count']+=1
                char_count[s[i]]['index'] = i
            else:
                char_count[s[i]] = {'count':1,'index':i}
        for k in char_count.keys():
            if char_count[k]['count'] == 1:
                return char_count[k]['index']
        return -1

if __name__ == '__main__':
    s24 = Solution024()
    print(s24.first_unique_char('abcabcbcde'))
