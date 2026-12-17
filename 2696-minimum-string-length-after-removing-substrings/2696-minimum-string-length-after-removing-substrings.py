class Solution:
    def minLength(self, s: str) -> int:
        #use stack
        #make pairs and remove whenever we come across a pair
        d={'B':'A', 'D':'C'}
        stack=[]
        for char in s:
            if char in d and len(stack)>0 and stack[-1]==d[char]:
                    stack.pop()
            else:
                stack.append(char)
        return len(stack)

        