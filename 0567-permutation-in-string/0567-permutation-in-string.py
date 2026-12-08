class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        #apply fixed size sliding window in s2, say s1 is of length 2, then substring in s2 should obviously be of length 2
        #if s1 has ab, then s2 should have ab or ba (length 2)
        
        #store all values of s1 in dict
        d1={}
        for i in s1:
            if i in d1:
                d1[i]+=1
            else:
                d1[i]=1
        k=len(s1)   #even the substring in s2 should be of same length coz this is the length of s1
        for i in range(len(s2)-k+1):  #until len(s2)-k+1 coz if we go till len(s2) then the substring wont be possible at len(s2)
            substring =s2[i:i+k]
            d2={}
            for i in substring:
                if i in d2:
                    d2[i]+=1
                else:
                    d2[i]=1
            if d1==d2:
                return True
        return False

