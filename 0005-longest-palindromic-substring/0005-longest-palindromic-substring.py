class Solution:
    def longestPalindrome(self, s: str) -> str:
        n=len(s)
        best_right=0
        best_left=0

        #for odd length pallindrome
        for i in range(len(s)):
            left=i-1
            right=i+1
            while left>=0 and right<=n-1 and s[left]==s[right]:
                if (right-left)>(best_right-best_left):
                    best_right,best_left=right,left
                right+=1
                left-=1


        #for even length pallindrome
        for i in range(len(s)):
            left=i
            right=i+1
            while left>=0 and right<=n-1 and s[left]==s[right]:
                if (right-left)>(best_right-best_left):
                    best_right,best_left=right,left
                right+=1
                left-=1
        return (s[best_left:best_right+1])

        
        