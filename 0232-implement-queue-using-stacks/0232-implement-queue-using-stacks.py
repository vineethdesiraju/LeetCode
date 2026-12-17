#push to stack 1, pop from stack 2, say we have 5 4 3 2 in stack, in stack 5 comes out first, but in queue 2 comes out
#push everything to new stack, then we get 2 3 4 5 , so 2 is on top, now if we pop we get 2, just like a queue
#now say we added 9 so the queue, it adds to the end and pops out at the end, so we can add it to stack 1, now stack 1 has 9, and stack to has 3 4 5 so the pop order is 3, then 4, then 5, after after this is empty, add 9 to the stack 2 , and pop it as well

#say we have 5 4 3 2 , we need to remove from queue, so 5 goes out, but 2 is on top of stack, so throw all into stack 2, now we have 2 3 4 5, we can remove 2, followed by 3 4 and 5
#say we have to add 9 followed by 8, so 8 is top of stack 1, add them to stack 1, now stack 1 has 9 8, and stack 2 has 2 3 4 5
#if we pop, 2 is out, then 3 4 and 5, now send all elements of stack 1 to stack 2, so we get 9 on top of stack 2, which is removed


class MyQueue:

    def __init__(self):
        self.s1=[] #push to stack 1
        self.s2=[] #pop from stack 2
        

    def push(self, x: int) -> None:
        self.s1.append(x)
        

    def pop(self) -> int:
        if not self.s2: #if s2 is empty, then add s1 elements
            while self.s1: 
                self.s2.append(self.s1.pop()) #pop all elements of s1 and add to s2
        return self.s2.pop()   #pop the top most element of s2
 
    def peek(self) -> int:
        if not self.s2:#if s2 is empty
            while self.s1:
                self.s2.append(self.s1.pop()) #pop all elements of s1 and add to s2
        return self.s2[-1]  #display the top of s2
        

    def empty(self) -> bool:
        return len(self.s1)==0 and len(self.s2)==0
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()