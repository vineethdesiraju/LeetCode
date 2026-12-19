class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
           #use greedy, take 3 variables that keep track of 5 10 and 20
        #anytime we get 5, increment 5's counter, if we get 10, increment 10s counter and decrement 5 by1, if we get 20, increment 20s counter, and either remove a 10+5 or 5+5+5
        #1.In a greedy approach, $5 bills are much more versatile than $10 bills (since $5 bills can make change for both $10 and $20, while $10 bills can only make change for $20). You should always try to give a $10 + $5 first, and only fall back to three $5 bills if you don't have a $10.

        five=0
        ten=0
        twenty=0
        for bill in bills:
            if bill==5:
                five+=1
            elif bill==10:
                if five==0:
                    return False
                else:
                    five-=1
                    ten+=1
            else:
                if five>0 and ten>0:
                    five-=1
                    ten-=1
                elif five>2:
                    five-=3
                
                else:
                    return False
        return True