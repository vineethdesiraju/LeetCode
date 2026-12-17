class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        #this is LC 20 again, but instead of returning False on a bad bracket, you delete it. To delete it, you need to know where it is, so the stack stores indices instead of characters.
        #we dont really care about the letters in between, just check if the pairs of brackets exist
        chars=list(s) #in order to edit the string we convert to list
        stack=[]
        for i in range(len(chars)):
            if chars[i]=='(':
                stack.append(i)   #append the index where we found (, so that we can delete later if needed
            elif chars[i]==')':
                if len(stack)>0: #ie stack already has some index, we can remove it coz this closing bracket pairs up with that index
                    stack.pop()
                else:
                    chars[i]=''  #it has no pair, so delete it from chars, so when we join it later as string we dont see it in the output
        for i in stack: #if after all this, a few opening brckets are left, make those indices also '' to delete from char
            chars[i]=''

        return "".join(chars)




        