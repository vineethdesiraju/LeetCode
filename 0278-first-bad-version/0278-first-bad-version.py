# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        #need to find first occurence of bad, use binary search
        #type 1 solution
        #if the function isBadVersion is true, then from there the values are all true (basically bad is true so its bad)
        l=0
        r=n-1
        ans=n #worst case the last one is bad
        while l<=r:
            m=(l+r)//2
            if isBadVersion(m): #if mid is true, either this can be first occurence of first occurence can be to its left
                ans=m
                r=m-1
            else:
                l=m+1
        return ans

        '''
        type 2 sol:
         l, r = 1, n

        while l < r:
            mid = (l + r) // 2
            if isBadVersion(mid):
                r = mid        # mid could be the first bad version, or it's to the left
            else:
                l = mid + 1    # mid is good, so first bad version is strictly to the right

        return l
        '''

        