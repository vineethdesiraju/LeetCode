class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxx=0
        curr=0
        s1=set()
        left=0
        for right in range(len(s)):
            while s[right] in s1:
                s1.remove(s[left])
                left+=1
            s1.add(s[right])
            curr=(right-left+1)
            maxx=max(curr,maxx)
        return maxx