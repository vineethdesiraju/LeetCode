class Solution:
    def convertToBase7(self, num: int) -> str:
        #long division of number with 7 and the answers is equal to all the remainders
        if num==0:
            return str(0)
        original_num=num
        num=abs(num)
        remainder=[]
        while num>0:
            rem=num%7
            remainder.append(str(rem))
            num//=7
        if original_num<0:
            remainder.append('-')
        remainder.reverse()
        return ''.join(remainder)




        