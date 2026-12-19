class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        s1=""
        i=0
        while i<len(words):
            s1+=words[i]
            if s1==s:
                return True
            else:
                i+=1
        return False




        