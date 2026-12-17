class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack=[0]*len(s)
        top=-1
        for c in s:
            if top>=0 and stack[top]==c:
                top-=1
            else:
                top+=1
                stack[top]=c
        return "".join(stack[:top+1])

        """
        stack=[]
        for c in s:
            if len(stack)>0 and stack[-1]==c:
                stack.pop()
            else:
                stack.append(c)
        return
        """

        