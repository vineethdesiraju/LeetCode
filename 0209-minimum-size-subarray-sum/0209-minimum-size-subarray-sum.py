class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        summ=0
        minn=100000000000000000
        left=0
        for right in range(len(nums)):
            summ+=nums[right]
            while summ>=target:
                minn=min(minn,right-left+1)
                summ-=nums[left]
                left+=1
        return 0 if minn==100000000000000000 else minn



            
            

        