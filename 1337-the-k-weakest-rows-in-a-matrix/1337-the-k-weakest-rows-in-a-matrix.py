class Solution:
    def kWeakestRows(self, mat: list[list[int]], k: int) -> list[int]:
        pairs=[]
        for idx,rows in enumerate(mat):   #enumerate has i as value and j as idx
            sum_rows=sum(rows)       
            pairs.append((sum_rows,idx))
        pairs.sort()
        result=[]
        for sum_rows,idx in pairs[:k]: #for all pairs upto kth value
            result.append(idx)

        return result

        