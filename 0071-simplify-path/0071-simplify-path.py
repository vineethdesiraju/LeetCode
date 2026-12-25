class Solution:
    def simplifyPath(self, path: str) -> str:
        stack=[]
        paths=path.split("/")
        for i in paths:
            if i=="" or i==".":
                continue
            elif i=="..":
                if len(stack)>0:
                    stack.pop()
            else:
                stack.append(i)
        return "/"+"/".join(stack)

                    

        