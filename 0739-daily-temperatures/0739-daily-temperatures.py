class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        #use monotonic stack
        #say [72 73 74 71 76 73] and an empty stack []
        #take d1 at 72, d2 at 73, if 73>72, , then append d2-d1(ie 1) in stack, then increment d1, then do the same
        #this is the brute force approach

        #optimized approach : use stack
        #the stack stores the indices of the temps array
        #sat we have [73,74,75,71,69,72,76,73], so first keep index of 73 in stack, so stack has 0
        #now 74 is greateer than 73, so i-j=1-0=1, so ans list has 1 in 0th index, meaning 73s immediate right is greater than 73
        #now 74 is in stack, and 75 is checked, as 75 is greater, 2-1=1, 1 is stored in index 1
        #now 71 comes, and is smaller than 75, so append it to stack, same with 69,72
        #now 76 comes, and is greater than 72, so store 6-5 in  index 5 of ans array, now compare 76 to 69, as 76 is greater , store 6-4 in idx 4, then compare 76 and 71, as 76 is greater, store 6-3 in idx 3, and store 6-2 in idx 2
        #now as stack is empty, append 76 to stack, now 73 arrives, which is less than 76 , so append it to stack
        #now the whole temp is iterated and idx of 76 and 73 are in stack, we dont need to keep 0s in the ans array for the index of 76 and 73 coz ans array already has 0 initially

        ans=[0]*len(temperatures)
        stack=[]
        for i in range(len(temperatures)):
            while len(stack)>0 and temperatures[i]>temperatures[stack[-1]]: #temp[stack[-1]] accesses the value of the top of stack, coz top of stack is the idx, and temp[idx] gives the value
                j=stack.pop() #pop the top and store in variable j, the popped value is the idx of the number
                ans[j]=i-j#store the value of i-j in the jth idx of ans array
            stack.append(i) #append the new idx only after stack is cleared
        return ans

        