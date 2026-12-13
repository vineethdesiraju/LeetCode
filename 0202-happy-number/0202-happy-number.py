class Solution:
    def isHappy(self, n: int) -> bool:
        #check for loop 
        #say  n=2, then we get 4, 16, 37 , 58 , 89, 145 , 42, 20, 4, 16, 37, ........
        #so if it doesnt become 1, it starts repeating itself after a point, making a loop, so use fast and slow pointers
        #floyd cycle
        def sumOfSquares(n):
            sum=0
            while n>0:
                digit=n%10
                sum=sum+(digit*digit)
                n=n//10
            return sum
        #start fast and slow at first digit
        slow=n
        fast=n
        #if fast equals 1, then its happy number
        while fast!=1: 
        #slow calls function on itself and becomes next value, ex if n=2 then slow starts at 2, but when it calls function it becomes 4, where as fast has function inside function so it becomes 16
            slow=sumOfSquares(slow)
            fast=sumOfSquares(sumOfSquares(fast))
            if fast==1:
                return True
        #if slow equals fast, then its a loop and not happy
            if slow==fast:
                return False
        return True
        


        
        

        