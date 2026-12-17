class Solution:
    def isValid(self, s: str) -> bool:
        d={')':'(','}':'{', ']':'[' }
    #in the stack, we only append opening brackets, and whenevr we come acrooss closing, we check if stack[-1] has the exact matching pair or not
        stack=[]
        for char in s:
            if char in d: #if the character is a closing bracket
                if len(stack)>0 and stack[-1]==d[char]: 
#say we encounter ), we have to check if ( is the latest element in stack, for this to happen, len(stack) should be>0
#and also d[char], ie d[)] should be (, meaning if we come across ) in the string, stack[-1] should be (, if it is, then we can safely remove it
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char) #if its opening bracket then append it to stack
        if len(stack)==0: #after the whole process if all elements are removed from stack then we got all pairs so return true
            return True
        else:
            return False
            


