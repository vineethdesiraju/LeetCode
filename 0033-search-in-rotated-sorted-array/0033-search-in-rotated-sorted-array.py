class Solution:
    def search(self, nums: list[int], target: int) -> int:
        #when we find mid, either left of it will be sorted or right of it will be sorted
        #find mid, and check if target is in sorted part, if yes then apply binary search there
        #else do left=mid+1 as the target exists there
        #now again in the unsorted part find mid, there must be a sorted part there as well, either on left of mid or right
        #if the target is in sorted part do bs, else do left=mid+1, and finally get the target

        low=0
        high=len(nums)-1
        while low<=high:
            mid=(low+high)//2
            if nums[mid]==target:
                return mid
            #if left half is sorted
            if nums[mid]>=nums[low]:
            #if target is in left half
                if nums[low]<=target<nums[mid]:
                    high=mid-1
            #if target is in right half 
                else:
                    low=mid+1
            #if right half is sorted
            else:
            #if target is in right half
                if nums[mid]<target<=nums[high]:
                    low=mid+1
            #if target is in left half
                else:
                    high=mid-1
        return -1


        
            
