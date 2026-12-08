import functools


class Solution022:
    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)

    def high_five(self,items):
        students_scores = {}
        for it in items:
            id,score = it[0],it[1]
            if id in students_scores:
                students_scores[id].append(score)
            else:
                students_scores[id] = [score]
        result = []
        for id,scores in students_scores.items():
            scores.sort(reverse=True)
            five_scores = scores
            if len(scores) > 5:
                five_scores = scores[:5]
            length_of_arr = len(five_scores)
            top_five_score_sum = functools.reduce(lambda x,y:(x+y), five_scores)
            result.append([id,top_five_score_sum//length_of_arr])
        result.sort(key=lambda x : x[0])
        return result

if __name__ == '__main__':
    s22 = Solution022()
    print(s22.high_five([[1,91],[1,92],[2,93],[2,97],[1,60],[2,77],[1,65],[1,87],[1,100],[2,100],[2,76]]))
