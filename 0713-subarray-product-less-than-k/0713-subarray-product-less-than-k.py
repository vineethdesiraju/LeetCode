class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        if k<=1:
            return 0
        i=0
        j=0
        count=0
        product=1
        while j<len(nums):
            product*=nums[j]
            #if product is invalid, shrink until valid
            while product>=k:
                product//=nums[i]
                i+=1
            count += (j-i+1)
            j+=1
        return count
            

        