class Solution039:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def kth_smallest_element(self,matrix, k):
        sorted_list = [e for mat in matrix for e in mat]
        sorted_list.sort()
        return sorted_list[k-1]

if __name__ == '__main__':
    s39 = Solution039()
    print(s39.kth_smallest_element([[2,6,8],[3,7,10],[5,8,11]],3))