class Solution050:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)


    def __merge__(self, left, right):
        res = []
        i,j=0,0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                res.append(left[i])
                i+=1
            else:
                res.append(right[j])
                j+=1
        res.extend(left[i:])
        res.extend(right[j:])
        return res
    def __merge_sort__(self, arr):
        if len(arr) <= 1:
            return "".join(arr)
        mid = len(arr)//2
        left = self.__merge_sort__(arr[:mid])
        right = self.__merge_sort__(arr[mid:])
        return "".join(self.__merge__(left, right))
    def group_anagrams(self,strs):
        hash_dict = {}
        for string in strs:
            hash = self.__merge_sort__(list(string))
            if hash in hash_dict:
                hash_dict[hash].append(string)
            else:
                hash_dict[hash] = [string]
        res = []
        for v in hash_dict.values():
            res.append(v)
        return res

if __name__ == '__main__':
    s50 = Solution050()
    print(s50.group_anagrams(["cat","tac","tea","eat"]))
