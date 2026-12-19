import numpy as np


class Solution053:

    def __init__(self):
        pass
    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def occurrencesOfElement(self,nums, queries, x):
        freq_map = {}
        for i in range(0, len(nums)):
            if nums[i] in freq_map:
                freq_map[nums[i]].append(i)
            else:
                freq_map[nums[i]] = [i]
        res = []
        for q in queries:
            if x not in freq_map:
                res.append(-1)
            else:
                res.append(-1 if (q-1) >= len(freq_map[x]) else freq_map[x][q-1])
        return res
if __name__ == '__main__':
    s53 = Solution053()
    #print(s53.getLargestOutlier([5,10,15,99]))
    print(s53.occurrencesOfElement([3,1,3,2,3],[1,2,3,4],3))
