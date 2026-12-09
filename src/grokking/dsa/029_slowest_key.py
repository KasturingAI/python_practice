class Solution029:
    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)


    def __max__(self, n1, n2):
        return n1 if n1 > n2 else n2

    def slowestKey(self,releaseTimes, keysPressed):
        start = 0
        max_time = 0
        res = ''
        for i in range(len(releaseTimes)):
            if (releaseTimes[i] - start) >= max_time:
                if (releaseTimes[i]-start) == max_time and res < keysPressed[i]:
                    res = keysPressed[i]
                elif (releaseTimes[i]-start) > max_time:
                    res = keysPressed[i]
                max_time = (releaseTimes[i] - start)
            start = releaseTimes[i]
        return res

if __name__ == '__main__':
    s29 = Solution029()
    print(s29.slowestKey([8,9,15,16],'wxyz'))
