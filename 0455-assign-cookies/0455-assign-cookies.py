class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        #use greedy algo, sort both arrays first
        #use 2 pointers, 1 pointer to each arrray from 0th idx, and keep checking if g[i]>=s[j]
        i=0
        j=0
        s.sort()
        g.sort()
        count=0
        while i<len(g) and  j<len(s):
            if g[i]>s[j]:
                j+=1
            else:
                i+=1
                j+=1
                count+=1
        return count
        