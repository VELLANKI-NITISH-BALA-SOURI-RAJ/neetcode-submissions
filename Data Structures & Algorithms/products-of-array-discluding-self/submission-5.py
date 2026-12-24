class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l=1
        r=1
        res=[1]*len(nums)
        pro=1
        for j in range(len(nums)-1,-1,-1):
            res[j]=res[j]*l
            l=l*nums[j]
        for i in range(len(nums)):
            res[i]=res[i]*r
            r=r*nums[i]
        return res
        