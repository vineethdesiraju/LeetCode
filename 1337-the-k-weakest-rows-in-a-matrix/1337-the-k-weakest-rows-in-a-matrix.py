class Solution:
    def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
        #all arrays are sorted, so find first zero in each row and all values before that first zero are 1s
        pairs=[]
        for i in range(len(mat)):
            row=mat[i] #to apply binary search in each row
            l=0
            r=len(row)-1
            ans= len(row)   #(worst case zero is the last element)
            while l<=r:
                mid=(l+r)//2
                if row[mid]==0:
                    ans=mid
                    r=mid-1
                else:
                    l=mid+1
            pairs.append((ans,i))#ans is the first occurence or zero, so before it all values are 1s, so we have ans number of 1s and the idx of that row is i
        pairs.sort()

        result=[]
        for ans,i in pairs[:k]:
            result.append(i)
        return result

'''or just find sum or each row and then sort
pairs = []
        for idx, row in enumerate(mat):
            sum_row=sum(row)
            pairs.append((sum_row, idx))   # Store (soldier_sum, row_index) directly

        pairs.sort()                      # Sorts by soldier_sum ascending, then row_index ascending

        result = []
        for sum_row,idx in pairs[:k]:
            result.append(idx)

        return result
'''



        