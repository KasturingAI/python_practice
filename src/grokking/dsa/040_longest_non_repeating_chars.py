class Solution040:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def find_longest_substring(self,input_str):
        max_len = 0
        freq_dict = {}
        i=0
        j=0
        while i < len(input_str):
            if input_str[i] not in freq_dict:
                freq_dict[input_str[i]] = i
            else:
                max_len = max(max_len, (i-j))
                j = max(j, freq_dict[input_str[i]] + 1)
                freq_dict[input_str[i]] = i
            i+=1
        max_len = max(max_len,i-j)

        return max_len

if __name__ == '__main__':
    s40 = Solution040()
    print(s40.find_longest_substring('abcdbea'))
    print(s40.find_longest_substring("aba"))
    print(s40.find_longest_substring('abccabcabcc'))
    print(s40.find_longest_substring('aaaabaaa'))
    print(s40.find_longest_substring('bbbbb'))