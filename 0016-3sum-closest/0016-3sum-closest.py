class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        nums.sort()
        n=len(nums)
        closest=float('inf')
        for i in range(n-2):
            j=i+1
            k=n-1
            while j<k:
                summ=nums[i]+nums[j]+nums[k]
                if abs(target-summ)<abs(closest-target):
                    closest=summ
                if summ>target:
                    k-=1
                elif summ==target:
                    return summ
                else:
                    j+=1
        return closest

        