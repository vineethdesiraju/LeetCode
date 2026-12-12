class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:#if a pair is found, either to its left or right, if number of elemenets are odd then the single element is in that part
    # 1 1 2 3 3 4 4 8 8 , mid is 3, 3 has a pair, on left of 3 3 , we have 1 1 2= odd, so single exists
    # in its right we have 4 4 8 8 = event, so no single exists
        low=0
        high=len(nums)-1
        while low<high:
            mid=(low+high)//2
            right=high-mid+1 #elements on right of mid including mid
            left=mid-low+1 #elements on left of mid including mid

            if nums[mid] ==nums[mid+1]: #meaning 2 elements in right are equal
                if right%2==1: #if right has 5 elements and 2 are equal, then right%2 is 1 only, we dont need to remove the 2 to check the rest
                    low=mid+2#low starts after the 2 equal numbers 
                else:
                    high=mid-1
            elif nums[mid]==nums[mid-1]:
                if left%2==1:
                    high=mid-2
                else:
                    low=mid+1
            else:
                return nums[mid] #if both left anf right of mid are not equal to mid, then thats the ans
        return nums[low] #do this coz if there is only 1 element, low and high are 0, then low<high fails and ans is null, but ans is actually the only element which is either in nums[low] or nums[high]

'''
1 1 2 3 3 4 4 8 8 
pair in 2, 11, 23,34,48,8
33 44 88 are failing because of 2
so only 11 is true pair, so we need to find first false pair, because after that pair all pairs are false, and return the first element of the first false pair

low=0
high=n-1
while low<=high:
    mid=low+high //2
    if mid%2==0:
        mid=mid-1 (to compar indices we need mid to be even, so that we can compare mid and mid+1) (01 23 45 67 etc)
        if nums[mid]==nums[mid+1]:
            low=mid+2
        else:
            ans=nums[mid]
            right=mid-1
reutrn ans
'''
        