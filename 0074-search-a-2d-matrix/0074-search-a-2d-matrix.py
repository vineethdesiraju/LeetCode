class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        t=m*n
        l=0
        h=t-1
        while l<=h:
            mid=(l+h)//2
            i=mid//n
            j=mid%n
            mid_num=matrix[i][j]
            if target==mid_num:
                return True
            elif target>mid_num:
                l=mid+1
            else:
                h=mid-1
        return False


        