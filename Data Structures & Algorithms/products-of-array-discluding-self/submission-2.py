class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        Routput=[1]*len(nums)
        prefix=1
        for i in range(len(nums)):
            Routput[i]=prefix
            prefix*=nums[i]
        suffix=1
        for i in  range(len(nums)-1,-1,-1):
            Routput[i]*=suffix
            suffix*=nums[i]
        return Routput