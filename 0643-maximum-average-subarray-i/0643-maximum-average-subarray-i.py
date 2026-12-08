class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        n=len(nums)
        curr=0
        #initialize the first subarray, say k=4, so first subarray is from 0 to 3
        for i in range(k):
            curr+=nums[i]
        maxx_avg = curr/k
        for i in range(k,n):
            curr+=nums[i] #increment by right value of original subarray
            curr-=nums[i-k] #decrement by left value
            #if k=4, initial subarray is from 0-3, so when we do curr+=nums[i] for i in range(k,n), curr goes to 5th idx
            #and if we -=nums[i-k], it becomes 5-4=1, 1st idx gets removed
            avg=curr/k
            maxx_avg=max(maxx_avg,avg)
        return maxx_avg


        