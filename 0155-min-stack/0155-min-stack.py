class MinStack:

    def __init__(self):
        self.stack=[]
        
        

    def push(self, value: int) -> None:
        if len(self.stack)==0:
            self.stack.append((value,value)) #say first value is 5, then stack looks like [[5,5]]
        else:
            prev_min=self.stack[-1][1]#stack of top of 1 will have previous min, in this case 5
            curr_min=min(value, prev_min) #say we add 2, so 2 is smaller than 5, so stack looks like [[5,5],[2,2]]
            #so that once we pop 2, we know our new curr min is 5
            self.stack.append((value,curr_min)) #we get each stack element to have its value and the curr min so far
        

    def pop(self) -> None:
        if len(self.stack)>0:
            self.stack.pop()
        

    def top(self) -> int:
        return self.stack[-1][0]
        

    def getMin(self) -> int:
        return self.stack[-1][1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()