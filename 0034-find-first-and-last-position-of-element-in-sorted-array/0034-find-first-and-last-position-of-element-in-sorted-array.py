class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        low=0
        n=len(nums)
        high=n-1
        ans1=-1
        ans2=-1
        while low<=high:
            mid=(low+high)//2
            if nums[mid]==target:
                ans1=mid
                high=mid-1
            elif nums[mid]>target:
                high=mid-1
            else:
                low=mid+1
        if ans1==-1:
            return [-1,-1]

        low=0
        high=n-1
        while low<=high:
            mid=(low+high)//2
            if nums[mid]==target:
                ans2=mid
                low=mid+1
            elif nums[mid]>target:
                high=mid-1
            else:
                low=mid+1

        return ans1,ans2

        if ans2==-1:
            return [-1,-1]
        

        