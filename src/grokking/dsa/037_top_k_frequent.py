class Solution037:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)


    def top_k_frequent(self,arr, k):
        freq_map = {}
        for ele in arr:
            if ele in freq_map:
                freq_map[ele] += 1
            else:
                freq_map[ele] = 1

        by_value = dict(sorted(freq_map.items(),key=lambda x:x[1],reverse=True))
        res = []
        for key in by_value.keys():
            if k > 0:
                res.append(key)
                k-=1
            else:
                break

        res = sorted(res)
        return res

if __name__ == '__main__':
    s37 = Solution037()
    print(s37.top_k_frequent([6,0,1,4,9,7,-3,1,-4,-8,4,-7,-3,3,2,-3,9,5,-4,0],6))