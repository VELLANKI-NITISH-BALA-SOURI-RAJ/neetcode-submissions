class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l=[0]*len(nums)
        r=[0]*len(nums)
        res=[1]*len(nums)
        pro=1
        for j in range(len(nums)-1,-1,-1):
            l[j]=pro
            pro=pro*nums[j]
            res[j]=res[j]*l[j]
        pro=1
        for i in range(len(nums)):
            r[i]=pro
            res[i]=res[i]*r[i]
            pro=pro*nums[i]
        return res
        