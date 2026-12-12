class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        #use binary search, type 2 to converge towards the ans rather than finding exact ans
        n=len(nums)
        right=n-1
        left=0
        while left<right:
            mid=(left+right)//2
            if nums[mid]>nums[mid+1]:
                right=mid
            else:
                left=mid+1
        return right

        '''using type 1:
        we can right the normal type 1 code as long as right=n-2 initially
        coz we compare nums[mid]>nums[mid+1]
        in type 2, l<r so mid never reaches n-1, but here l<=r so mid can reach n-1
        then if we compare with mid+1 then mid goes to n and its out of bounds
        '''
        
        

        