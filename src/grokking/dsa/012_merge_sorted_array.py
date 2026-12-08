class Solution012:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def __merge__(self, left, m, right,n):
        res = []
        i,j=0,0
        while i<m and j < n:
            if left[i] <= right[j]:
                res.append(left[i])
                i+=1
            else:
                res.append(right[j])
                j+=1
        res.extend(left[i:m])
        res.extend(right[j:n])
        return res


    def merge_sorted(self,nums1, m, nums2, n):
        return self.__merge__(nums1,m,nums2,n)

if __name__ == '__main__':
    s12 = Solution012()
    print(s12.merge_sorted([1,2,3,4,5,0,0,0],5,[5,6,7,8,9],5))


