class Solution025:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return  super().__new__(cls)

    def fizzBuzz(self,n):
        answer = []
        for i in range(0, n):
            if (i+1) % 3 == 0 and (i+1)%5==0:
                answer.append('FizzBuzz')
            elif (i+1)%3==0 and not (i+1)%5==0:
                answer.append('Fizz')
            elif (i+1)%5==0 and not (i+1)%3 == 0:
                answer.append('Buzz')
            else:
                answer.append(str(i+1))

        return answer
