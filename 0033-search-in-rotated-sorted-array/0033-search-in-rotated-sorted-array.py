class Solution:
    def search(self, nums: list[int], target: int) -> int:
        #find min index similar to leetcode 153
        n=len(nums)
        l=0
        r=n-1
        while l<r:
            m=(l+r)//2
            if nums[m]>nums[r]:
                l=m+1
            else:
                r=m
        min_index=l

        #new binary search, from 0 to pivot, and pivot to n-1
        if min_index==0:
            l=0
            r=n-1
        elif target>=nums[0] and target<=nums[min_index-1]:  #if its in the left partition
            l=0
            r=min_index-1
        else:
            l=min_index
            r=n-1
        while l<=r:
            m=(l+r)//2
            if nums[m]==target:
                return m
            elif nums[m]<target:
                l=m+1
            else:
                r=m-1
        return -1



        