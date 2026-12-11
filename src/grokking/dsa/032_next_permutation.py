class Solution032:

    def __init__(self):
        pass

    def __new__(cls, *args, **kwargs):
        return super().__new__(cls)


    def nextPermutation(self,nums):
        pivot = -1
        for i in range(len(nums)-1, 0, -1):
            if nums[i] > nums[i-1]:
                pivot = i-1
                break
        nums[pivot+1:] = sorted(nums[pivot+1:])
        for i in range(pivot+1,len(nums)):
            if nums[i] > nums[pivot]:
                temp = nums[i]
                nums[i] = nums[pivot]
                nums[pivot] = temp
                break

if __name__ == '__main__':
    s32 = Solution032()
    #s32.nextPermutation([4,1,5,2])
    #s32.nextPermutation([2,3,1,3])
    s32.nextPermutation([1,5,1,1])
    #s32.nextPermutation([5,3,4,2])
    s32.nextPermutation([1,4,3,2])


