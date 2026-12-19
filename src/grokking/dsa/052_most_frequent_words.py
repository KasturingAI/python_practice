class Solution052:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __merge__(self,left, right):
        res = []
        i,j=0,0
        while i < len(left) and j < len(right):
            if left[i][1] > right[j][1]:
                res.append(left[i])
                i+=1
            elif left[i][1] < right[j][1]:
                res.append(right[j])
                j+=1
            else:
                if left[i][0] <= right[j][0]:
                    res.append(left[i])
                    i+=1
                else:
                    res.append(right[j])
                    j+=1
        while i < len(left):
            res.append(left[i])
            i+=1
        while j < len(right):
            res.append(right[j])
            j+=1
        return res

    def __merge_sort__(self, arr):
        if len(arr) <= 1:
            return arr
        mid = len(arr)//2
        left = self.__merge_sort__(arr[:mid])
        right = self.__merge_sort__(arr[mid:])
        return self.__merge__(left,right)

    def top_k_frequent_words(self,words, k):
        freq_map = {}
        for word in words:
            if word in freq_map:
                freq_map[word]+=1
            else:
                freq_map[word] = 1
        sorted_arr = self.__merge_sort__(list(freq_map.items()))
        res = []
        itr = iter(sorted_arr)
        while k > 0:
            res.append(next(itr)[0])
            k-=1
        return res

if __name__ == '__main__':
    s52 = Solution052()
    print(s52.top_k_frequent_words(["lion","bear","tiger","lion","bear","tiger"],3))