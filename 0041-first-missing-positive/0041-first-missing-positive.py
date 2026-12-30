class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n=len(nums)
        for i in range(len(nums)):
            while 1<=nums[i]<=len(nums) and nums[nums[i]-1]!=nums[i]:
                nums[nums[i]-1],nums[i]=nums[i],nums[nums[i]-1]
        for i in range(len(nums)):
            if nums[i]!=i+1:
                return (i+1)
        return n+1


        #say we have [1 2 3 4 5 6 7]
        #if all vals are present, 1 will always be at idx 0, 2 at 1, 3 at 2 and so on
        #values miss only if any value repeats or if any value is negative
        #so keep swapping by placing each element to its corect position, and the first element out of its position is the target

        #say [-3,1,2,4,5,6], in this case ans is 3
        #now -3 isnt in the right place, but its not in the range of 1 to 6, because if all elements were present the array would look like [ 1 2 3 4 5 6], so skip it, now we have 1, its not in the right place, so swap it with whatevr is in its place
        #now we have [1,-3,2,4,5,6], now again 2 isnt in the right place, so swap with -3 to get it to its normal place

        #now 4 is in the right place, so move on , so is 5 and 6
        #afteer all iteraitons, we will have [1,2,-3,4,5,6], so clearly -3 is in the place of 3, so there is a miss match in the 2nd index where we should be having 3, hence 3 is the first missing val

        #now say we have [-2,1,3,5,6,3], here first missing element is 2
        #start from -2, its not a part of the 1 2 3 4 5 6 list so move, now we have 1, keep it in original spot: 1 -2 3 5  6 3
        #now 3 is in right spot, 5 isnt, so swap at its correct place, so we have -2 1 3 6 5 3, now 6 is also not in the right spot, so swap, so we have -2 1 3 3 5 6, now the 2nd 3 isnt in the right spot, but if we swap it we aldy have 3, so itll be an infinite loop , so if the val aldy exists then ignore

    

        