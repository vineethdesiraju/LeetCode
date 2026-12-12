class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        low=0
        n=len(nums)
        high=n-1
        ans1=-1
        ans2=-1

        #for first occurence, do binary search, once we get mid==target, we dont want any mid=target thats greater than curent mid coz we need first occcurence, so do high=mid-1 to search for mids=target that are less than current mid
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
        #for last occurence, do binary search, once we get mid==target, we dont want any mid=target thats less than curent mid coz we need last occcurence, so do low=mid+1 to search for mids=target that are greater than current mid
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
        

        