class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        #create empty string, keep adding each element of the list to the string in each iteration and compare if its equal to the original string, if yes return true, else keep checking until last element in list, if we dont find then return F
        s1=""
        i=0
        while i<len(words):
            s1+=words[i]
            if s1==s:
                return True
            else:
                i+=1
        return False




        