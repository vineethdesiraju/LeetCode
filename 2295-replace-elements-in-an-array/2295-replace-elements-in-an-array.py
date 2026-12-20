class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d={}
        for i in range(len(nums)):
            val=nums[i]
            d[val]=i

        for old,new in operations:
             # Find where old_val is sitting
            idx = d[old]
            #we got the index, so the same index in nums should be updated
            nums[idx]=new
            #update the same new index in dictionary too
            d[new]=idx
        return nums
        