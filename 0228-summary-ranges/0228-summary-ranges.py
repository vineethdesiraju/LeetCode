class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        result=[]
        left=0
        n=len(nums)
        while left<n:
            right=left
            while right<n-1 and nums[right]+1==nums[right+1]:
                right+=1
            if left ==right:
                result.append(str(nums[left]))
            else:
                result.append(str(nums[left]) +'->' + str(nums[right]) )
            left=right+1
        return result
        

        