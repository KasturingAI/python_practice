class Solution055:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def removeOccurrences(self,s, part):
        prev_len = -1
        while len(s) > 0:
            if prev_len == len(s):
                break
            prev_len = len(s)
            s = s.replace(part,'')
        return s

if __name__ == '__main__':
    s55 = Solution055()
    print(s55.removeOccurrences('algorithm','data'))
    print(s55.removeOccurrences('banana','banana'))
    print(s55.removeOccurrences('abracadabra','a'))
    print(s55.removeOccurrences('ababa','aba'))
    print(s55.removeOccurrences('cababcab','cab'))