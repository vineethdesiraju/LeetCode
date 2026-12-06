class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        l=1 #speed of eating =0 makes no sense, take 1 initially
        r=max(piles)
        ans=r #r is a guaranteed ans coz at a rate of max piles per hour koko will definitely finish all bananas
        while l<=r:
            mid=(l+r)//2
            hour=0
            for p in piles:
                hour+=ceil(p/mid)
            if hour<=h:
                ans=mid
                r=mid-1
            else:
                l=mid+1
        return ans

        #In Koko Eating Bananas, any speed that finishes in <= h hours is a valid candidate—not just hours == h. Because you are looking for the smallest valid speed, you can't stop the first time you find a working speed, hence we do ans=mid in any hour<=h


        