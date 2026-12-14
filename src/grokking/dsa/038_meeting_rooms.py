class Solution038:
    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)



    def find_sets(self,intervals):
        interval_dict = {}
        for i in range(len(intervals)):
            start = intervals[i][0]
            end = intervals[i][1]
            if start in interval_dict:
                interval_dict[start] += 1
            else:
                interval_dict[start] = 1
            if end in interval_dict:
                interval_dict[end] -=1
            else:
                interval_dict[end] = -1
        sorted_intervals_list = sorted(interval_dict.items(),key=lambda x:x[0])
        min_room = 0
        max_so_far = 0
        for k,v in sorted_intervals_list:
            min_room += v
            max_so_far = max(max_so_far,min_room)
        return max_so_far

if __name__ == '__main__':
    s38 = Solution038()
    print(s38.find_sets([[2,8],[3,4],[3,9],[5,11],[8,20],[11,15]]))
    print(s38.find_sets([[1,3],[2,6],[8,10],[9,15],[12,14]]))
    print(s38.find_sets([[1,2],[4,6],[3,4],[7,8]]))
    print(s38.find_sets([[1,7],[2,6],[3,7],[4,8],[5,8]]))
    print(s38.find_sets([[1,2],[1,2],[1,2]]))



