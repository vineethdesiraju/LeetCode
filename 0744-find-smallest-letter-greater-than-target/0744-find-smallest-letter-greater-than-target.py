class Solution:
    def nextGreatestLetter(self, letters: list[str], target: str) -> str:
        low=0
        high=len(letters)-1
        if ord(letters[high])>ord(target):
            while low<high:
                mid=(low+high)//2
                if ord(letters[mid]) >ord(target):
                    high=mid
                else:
                    low=mid+1
            return letters[high]
        return letters[0]



        