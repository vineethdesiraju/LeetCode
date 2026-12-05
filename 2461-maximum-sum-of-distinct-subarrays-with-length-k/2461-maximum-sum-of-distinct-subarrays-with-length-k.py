class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        s=set()
        cur_sum=0
        maxx=0
        left=0
        for right in range(len(nums)):
            while nums[right] in s or len(s)==k:
                s.remove(nums[left])
                cur_sum-=nums[left]
                left+=1
            s.add(nums[right])
            cur_sum+=nums[right]
            if len(s)==k:
                maxx=max(maxx,cur_sum)
        return maxx

        