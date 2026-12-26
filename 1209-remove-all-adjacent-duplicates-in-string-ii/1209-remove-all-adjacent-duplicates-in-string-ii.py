class Solution:
    def removeDuplicates(self, s: str, k: int) -> str:
        #make a stack that has character and count pair, and increment count of char if top element is equal to the new element thats coming in
        #ex: d e e e d b b c c c b d a a 
        # first d:1, then e:1, e:2, e:3, once e=3, pop e
        #now we have d:1, d:2, b:1, b:2, c:1,c:2c:3, so pop c
        #keep doing this till we get a:2 at the end, 
        #the array would look like this [['a',2]]
        #say a is char, 2 is count, do char*count to get ['aa'], which is our ans

        stack=[]
        for i in s:
            if len(stack)>0 and stack[-1][0]==i: #if top of stack is equal to the new entering element
                stack[-1][1]+=1 # increment its count
                if stack[-1][1]==k: #if count reached k, then pop it
                    stack.pop()
            else:
                stack.append([i,1]) #initiate the new  i as 1
        res=[]
        for pair in stack:#say first pair [['a',2]]
            char=pair[0] #char is a
            count=pair[1] #count is 2
            res.append(char*count) #it gives [['aa']]

        return ("".join(res)) #we get aa as a string


        