class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nc=[]
        for i , num in enumerate(nums):
            nc.append([num,i])
        nc.sort()
        i,j=0,len(nums)-1
        while i<j:
            cur =nc[i][0]+nc[j][0]
            if cur ==target:
                return [min(nc[i][1],nc[j][1]),max(nc[i][1],nc[j][1])]
            elif cur < target:
                i+=1
            else:
                j-=1
        return []