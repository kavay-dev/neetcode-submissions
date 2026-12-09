class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        og_len=len(nums)
        while val in nums:
            nums.remove(val)
        k=len(nums)
        for i in range(og_len-k):
            nums.append(1)
        return k