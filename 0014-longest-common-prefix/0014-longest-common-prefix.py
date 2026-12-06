class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        min_length=float('inf')
        for s in strs:
            min_length=min(min_length, len(s))
        i=0
        while i<min_length:
            for s in strs:
                if s[i]!=strs[0][i]:         #compare eahch string with a reference 0th string coz all should be same anyways
                    return s[:i]        #if its not okay at i, it must be okay till i
            i+=1
        return s[:i]


        
        