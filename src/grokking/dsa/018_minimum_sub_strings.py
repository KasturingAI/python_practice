class Solution018:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def min_length(self,s):
        i=0
        while len(s) > 0 and i <len(s):
            if s[i:i+2] == 'AB' or s[i:i+2] == 'CD':
                s= s[:i] + s[i+2:]
                i=(i-1) if (i-1) >=0 else 0
                continue
            i+=1
        return len(s)

if __name__ == '__main__':
    s18 = Solution018()
    print(s18.min_length("EAAAACABDBBBBR"))