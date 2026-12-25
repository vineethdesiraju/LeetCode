class Solution:
    def simplifyPath(self, path: str) -> str:
        stack=[]
        paths=path.split("/")
        #split wrt /, so /home//foo/ becomes ["", "home","",foo, ""]
        for i in paths:
            if i=="" or i==".":
        #"ignore . as thats what the q says, ignore empty spaces becase we are appending all the words with slashes at the end anyways"
                continue
        #only pop the element if the elemet before .. exists
            elif i=="..":
                if len(stack)>0:
                    stack.pop()
            else:
                stack.append(i)
        #the first slash is for the slash before the first element, and the "/".join is for slahes between the paths
        return "/"+"/".join(stack)

                    

        