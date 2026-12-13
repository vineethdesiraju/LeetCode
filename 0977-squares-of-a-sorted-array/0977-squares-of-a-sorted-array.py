class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        #if we square all values, the largest numbers will be on 0th and nth index coz highest negative sq and positive sq are on either sides
        #keeping sotring larger values in result and reverse result at the end
        
        left=0
        right=len(nums)-1
        result=[]
        while left<=right:
            x=nums[left]*nums[left]
            y=nums[right]*nums[right]
            if x>y:
                result.append(x)
                left+=1
            else:
                result.append(y)
                right-=1
        return result[::-1]



        