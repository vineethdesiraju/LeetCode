class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # k=p[j]-p[i-1] -> p[j]-k=p[i-1]
        #in case of i=0, p[j]-k=0,,,p[j]=k,,hence initialize d={0:1}
        #or just say if p[j]-k==0 then count+=1, meaning subarray value starting from i=0 gives a value k
        d={}
        count=0
        pref=[0]*len(nums)
        pref[0]=nums[0]

        for i in range(1,len(nums)):
            pref[i]=pref[i-1]+nums[i]
        for num in pref:
            if num-k==0:   
                count+=1
            if (num -k) in d:
                count+=d[num -k]
            if num in d:
                d[num]+=1
            else:
                d[num]=1
        return(count)

        
        
        