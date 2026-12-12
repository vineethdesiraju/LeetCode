class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        #use two pointer approach
        left=0
        right=len(arr)-1
        while right-left+1>k:#as long as the total window is greater than k, coz we need k elements in output 
            if abs(arr[left]-x) >abs(arr[right]-x): #if left is greater, increment it coz we need closest answers
                left+=1
            else:
                right-=1
        return arr[left:right+1]
        

        