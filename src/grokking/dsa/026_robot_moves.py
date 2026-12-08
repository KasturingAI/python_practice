class Solution026:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def judgeCircle(self,moves):
        i,j=0,0
        for move in moves:
            if move == 'U':
               i-=1
            elif move == 'R':
                i+=1
                j+=1
            elif move == 'L':
                i-=1
                j-=1
            else:
                i+=1

        return i==0 and j==0

if __name__ == '__main__':
    s26 = Solution026()
    print(s26.judgeCircle(['U','R','D','L','L']))