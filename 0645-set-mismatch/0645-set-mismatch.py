class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        d=-1
        m=-1
        my_set=set() # this is a set not a dictionary 
        n= len(nums)
        for i in range(len(nums)):
            if nums[i] not in my_set:
                my_set.add(nums[i])
            else:
                d=nums[i]
        # we have to find the missing number now
        # m=(n*n+1)//2-sum(my_set)
        for i in range(1,n+1):
            if i not in my_set: # set takes O(1) time complexity when compare to the list O(n)
                m=i
        return [d,m]
        


        