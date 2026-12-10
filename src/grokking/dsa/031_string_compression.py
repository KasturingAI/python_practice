class Solution031:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def compress(self,chars):
        if len(chars) <= 1:
            return len(chars)
        i,j=0,1
        count = 1
        res = []
        while i < len(chars) and j < len(chars):
            if chars[i] == chars[j]:
                count+=1
                j+=1
            else:
                res.append(chars[i])
                if count > 1:
                    count_char = ''
                    temp_count = count
                    while temp_count > 0:
                        rem = (temp_count%10)
                        count_char += chr(rem+48)
                        temp_count //= 10
                    count_char = count_char[::-1]
                    for char in count_char:
                        res.append(char)
                count = 1
                i=j
                j+=1
        if count > 1:
            res.append(chars[i])
            count_char = ''
            temp_count = count
            while temp_count > 0:
                rem = (temp_count%10)
                count_char += chr(rem+48)
                temp_count //= 10
            count_char = count_char[::-1]
            for char in count_char:
                res.append(char)
        elif count == 1:
            res.append(chars[i])
        for i in range(0, len(res)):
            chars[i] = res[i]
        return len(res)

if __name__ == '__main__':
    s31 = Solution031()
    print(s31.compress(["a","a","b","b","c","c","c"]))
    print(s31.compress(["a","b","c"]))
    print(s31.compress(["a","b","b","b","b","b","b","b","b","b","b","b","b"]))
    print(s31.compress(["1"]))
    print(s31.compress(["@","@","#","#","#","$"]))
