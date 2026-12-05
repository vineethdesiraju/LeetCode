class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        prefix=[0]*len(nums)
        prefix[0]=nums[0]
        for i in range(1,len(nums)):
            prefix[i]=nums[i]+prefix[i-1]
        seen = {0: -1}
        for i in range(len(prefix)):
            rem = prefix[i] % k
            if rem in seen:
                if i - seen[rem] >= 2:
                    return True
            else:
                seen[rem] = i

        return False

        


        