class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        d={}
        res=[]
        for i in bulbs:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for i in d:
            if d[i]%2!=0:
                res.append(i)
        res.sort()
        return (res)
        
        