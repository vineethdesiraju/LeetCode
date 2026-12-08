class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        #window is invalid if number of zeros>k, so the window is valid as long as zeros<=k
        maxx=0
        num_zeros=0
        n=len(nums)
        l=0
        r=0
        while r<len(nums):
            if nums[r]==0:
                num_zeros+=1
            #if zeros>k, and if nums[left] has zero, just increment left so that zeros decrease, and increment left until the zeros become less than k
            while num_zeros>k:
                if nums[l]==0:
                    num_zeros-=1
                l+=1
            w=r-l+1
            maxx=max(maxx,w)
            r+=1


        return maxx

         
        